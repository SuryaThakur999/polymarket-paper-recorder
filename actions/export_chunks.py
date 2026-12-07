"""Export new rows of a recorder shift as gz CSV chunks and push them to the `data` branch worktree.

Several shifts push to the same branch and all rewrite STATUS.md, so a plain pull --rebase can conflict and leave
the worktree stuck. Each attempt therefore starts from a fresh origin/data, rebuilds the chunk from the local
database, and only advances the export state after the push succeeded. Nothing is lost on a failed push."""
import sqlite3, csv, gzip, json, os, sys, subprocess, time, datetime as dt
db, wt, shift, stf = sys.argv[1:5]
st = json.load(open(stf)) if os.path.exists(stf) else {}
c = sqlite3.connect(f"file:{db}?mode=ro", uri=True, timeout=30)
sh = lambda *a: subprocess.run(a, cwd=wt, capture_output=True, text=True)

def dump(q, path):
    cur = c.execute(q); rows = cur.fetchall()
    if not rows: return 0
    with gzip.open(path + ".tmp", "wt", newline="") as f:
        w = csv.writer(f); w.writerow([x[0] for x in cur.description]); w.writerows(rows)
    os.replace(path + ".tmp", path); return len(rows)

def build():
    """Write chunk files for rows after the last pushed id. Returns (rows written, new export state, day, hm, now)."""
    now = dt.datetime.now(dt.timezone.utc); day = now.strftime("%Y%m%d"); hm = now.strftime("%H%M%S")
    d = os.path.join(wt, "live", day); os.makedirs(d, exist_ok=True); n_new = 0; new_st = dict(st)
    for t in ("raw_events", "book_snapshots", "trades"):
        last = st.get(t, 0); mx = c.execute(f"select coalesce(max(id),0) from {t}").fetchone()[0]
        if mx > last:
            n_new += dump(f"select * from {t} where id>{last} and id<={mx} order by id", f"{d}/{t}_{shift}_{hm}.csv.gz"); new_st[t] = mx
    md = os.path.join(wt, "meta", shift); os.makedirs(md, exist_ok=True)
    for t in ("markets", "sessions", "ws_conns", "gaps", "gap_minutes"): dump(f"select * from {t}", f"{md}/{t}.csv.gz")
    json.dump({"shift": shift, "updated_utc": now.isoformat(), "rows_since_start": new_st}, open(f"{md}/status.json", "w"))
    # STATUS.md at the data branch root, readable on phone in the GitHub app (latest shift wins)
    try:
        L = ["# Recorder status", "", f"Shift `{shift}`, updated {now.strftime('%Y-%m-%d %H:%M:%S')} UTC. Paper only, public data, no keys, no orders.", ""]
        tot = {t: c.execute(f"select count(*) from {t}").fetchone()[0] for t in ("raw_events", "book_snapshots", "trades", "gaps")}
        L += [f"This shift so far: {tot['raw_events']:,} events, {tot['book_snapshots']:,} book snapshots, {tot['trades']:,} trades, {tot['gaps']} flagged gaps.", "", "| Market | Reward/day | Events | Trades | Last event (UTC) |", "|---|---|---|---|---|"]
        for cid, q, rate in c.execute("select condition_id,question,rate_per_day from markets").fetchall():
            e, last = c.execute("select count(*),max(recv_ms) from raw_events where market=?", (cid,)).fetchone()
            tr = c.execute("select count(*) from trades where market=?", (cid,)).fetchone()[0]
            lt = dt.datetime.fromtimestamp(last / 1000, dt.timezone.utc).strftime("%H:%M:%S") if last else "-"
            L.append(f"| {q.replace('|', '/')} | ${rate:g} | {e:,} | {tr:,} | {lt} |")
        L += ["", "Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml", "Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading."]
        open(os.path.join(wt, "STATUS.md"), "w").write("\n".join(L) + "\n")
    except Exception as ex: print("status md failed", ex)
    return n_new, new_st, day, hm

ok = False
for i in range(8):
    sh("git", "rebase", "--abort")                        # clear any half-finished rebase from older runs
    sh("git", "fetch", "-q", "origin", "data")
    if sh("git", "rev-parse", "--verify", "-q", "origin/data").returncode == 0:
        sh("git", "reset", "-q", "--hard", "origin/data")  # always start from the remote tip: no rebase conflicts
    n_new, new_st, day, hm = build()
    sh("git", "add", "-A")
    if sh("git", "diff", "--cached", "--quiet").returncode == 0:
        ok = True; break
    sh("git", "commit", "-q", "-m", f"chunk {shift} {day}T{hm}Z (+{n_new} rows)")
    r = sh("git", "push", "-q", "origin", "HEAD:data")
    if r.returncode == 0: print("pushed", n_new, "rows"); ok = True; break
    time.sleep(2 + i * 3)
if not ok: print("push failed", r.stderr[-300:]); sys.exit(1)
os.makedirs(os.path.dirname(stf) or ".", exist_ok=True); json.dump(new_st, open(stf, "w"))   # advance state only after the push
