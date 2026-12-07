"""Export new rows of a recorder shift as gz CSV chunks and push them to the `data` branch worktree."""
import sqlite3, csv, gzip, json, os, sys, subprocess, time, datetime as dt
db, wt, shift, stf = sys.argv[1:5]
st = json.load(open(stf)) if os.path.exists(stf) else {}
c = sqlite3.connect(f"file:{db}?mode=ro", uri=True, timeout=30)
now = dt.datetime.now(dt.timezone.utc); day = now.strftime("%Y%m%d"); hm = now.strftime("%H%M%S")
d = os.path.join(wt, "live", day); os.makedirs(d, exist_ok=True); n_new = 0
def dump(q, path):
    cur = c.execute(q); rows = cur.fetchall()
    if not rows: return 0
    with gzip.open(path + ".tmp", "wt", newline="") as f:
        w = csv.writer(f); w.writerow([x[0] for x in cur.description]); w.writerows(rows)
    os.replace(path + ".tmp", path); return len(rows)
for t in ("raw_events", "book_snapshots", "trades"):
    last = st.get(t, 0); mx = c.execute(f"select coalesce(max(id),0) from {t}").fetchone()[0]
    if mx > last:
        n_new += dump(f"select * from {t} where id>{last} and id<={mx} order by id", f"{d}/{t}_{shift}_{hm}.csv.gz"); st[t] = mx
md = os.path.join(wt, "meta", shift); os.makedirs(md, exist_ok=True)
for t in ("markets", "sessions", "ws_conns", "gaps", "gap_minutes"): dump(f"select * from {t}", f"{md}/{t}.csv.gz")
json.dump({"shift": shift, "updated_utc": now.isoformat(), "rows_since_start": st}, open(f"{md}/status.json", "w"))
os.makedirs(os.path.dirname(stf) or ".", exist_ok=True); json.dump(st, open(stf, "w"))
sh = lambda *a: subprocess.run(a, cwd=wt, capture_output=True, text=True)
sh("git", "add", "-A")
if sh("git", "diff", "--cached", "--quiet").returncode != 0:
    sh("git", "commit", "-q", "-m", f"chunk {shift} {day}T{hm}Z (+{n_new} rows)")
for i in range(6):
    r = sh("git", "push", "-q", "origin", "HEAD:data")
    if r.returncode == 0: print("pushed", n_new, "rows"); break
    sh("git", "pull", "--rebase", "-q", "origin", "data"); time.sleep(2 + i * 3)
else: print("push failed", r.stderr[-300:]); sys.exit(1)
