import sqlite3, json, time, os, html, datetime as dt
BASE="/home/sandbox/pmrec"; c=sqlite3.connect(f"file:{BASE}/data/pmrec.sqlite?mode=ro", uri=True, timeout=30)
now=int(time.time()*1000); iso=lambda ms: dt.datetime.fromtimestamp(ms/1000,dt.timezone.utc).strftime("%d %b %H:%M:%S") if ms else "-"
ago=lambda ms: "-" if not ms else (f"{(now-ms)//1000}s ago" if now-ms<120000 else f"{(now-ms)//60000} min ago" if now-ms<7200000 else f"{(now-ms)//3600000} h ago")
start=c.execute("select min(start_ms) from sessions").fetchone()[0] or now
total_min=max(1,(now-start)//60000); gapmin=c.execute("select count(*) from gap_minutes").fetchone()[0]
cov=max(0,100*(1-gapmin/total_min))
ck=json.load(open(f"{BASE}/state/checkpoint.json")) if os.path.exists(f"{BASE}/state/checkpoint.json") else {}
age=(now-ck.get("updated_ms",0))/1000; alive = age<90 and ck.get("stats",{}).get("ws_up")
rows=[]
for cid,q,rate,ms_,yt,nt in c.execute("select condition_id,question,rate_per_day,max_spread,yes_token,no_token from markets"):
    ev=c.execute("select count(*),max(recv_ms) from raw_events where market=?",(cid,)).fetchone()
    tr=c.execute("select count(*),max(ts_ms) from trades where market=?",(cid,)).fetchone()
    bk=c.execute("select bids,asks,recv_ms from book_snapshots where asset_id=? order by id desc limit 1",(yt,)).fetchone()
    mid=spr="-"
    if bk:
        try:
            b=max(float(x["price"]) for x in json.loads(bk[0])); a=min(float(x["price"]) for x in json.loads(bk[1])); mid=f"{(a+b)/2:.3f}"; spr=f"{(a-b)*100:.1f}c"
        except Exception: pass
    rows.append((q,rate,ms_,ev[0],tr[0],max(ev[1] or 0,tr[1] or 0),mid,spr))
tot=ck.get("counts",{})
gaps=c.execute("select start_ms,end_ms,reason from gaps order by id desc limit 8").fetchall()
ng=c.execute("select count(*), coalesce(sum(end_ms-start_ms),0) from gaps").fetchone()
sess=c.execute("select count(*) from sessions").fetchone()[0]
e=html.escape
h=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="300"><meta name="robots" content="noindex"><title>Polymarket paper recorder</title>
<style>body{{font:15px -apple-system,system-ui,sans-serif;margin:0;padding:14px;background:#0f1115;color:#e8eaed}}h1{{font-size:20px;margin:0 0 4px}}.s{{color:#9aa0a6;font-size:12px}}.k{{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:12px 0}}.k div{{background:#1a1d24;border-radius:10px;padding:10px}}.k b{{display:block;font-size:19px}}.m{{background:#1a1d24;border-radius:10px;padding:10px;margin:8px 0}}.m h3{{font-size:14px;margin:0 0 6px;line-height:1.3}}.m p{{margin:2px 0;font-size:13px;color:#c4c7cc}}.ok{{color:#5bd68a}}.bad{{color:#ff7a70}}table{{width:100%;font-size:12px;border-collapse:collapse}}td{{padding:3px 0;border-bottom:1px solid #2a2e37}}</style></head><body>
<h1>Polymarket paper recorder</h1><div class="s">Paper only. Public data, no wallet, no orders. Updated {iso(now)} UTC (page refreshes every 5 min, rebuilt every ~20).</div>
<div class="k"><div>Status<b class="{'ok' if alive else 'bad'}">{'Recording' if alive else 'DOWN / stale'}</b><span class="s">heartbeat {int(age)}s ago</span></div>
<div>Coverage<b>{cov:.1f}%</b><span class="s">{gapmin} gapped min of {total_min}</span></div>
<div>Raw events<b>{tot.get('raw_events',0):,}</b></div><div>Book snapshots<b>{tot.get('book_snapshots',0):,}</b></div>
<div>Trades<b>{tot.get('trades',0):,}</b></div><div>Running since<b>{iso(start)}</b><span class="s">{sess} process starts, {ng[0]} gaps ({ng[1]//1000}s)</span></div></div>
<h2 style="font-size:16px">Markets ({len(rows)})</h2>"""
for q,rate,ms_,ev,tr,last,mid,spr in rows:
    h+=f'<div class="m"><h3>{e(q)}</h3><p>Reward ${rate:g}/day, max spread {ms_:g}c</p><p>Mid {mid}, spread {spr}</p><p>{ev:,} events, {tr:,} trades</p><p>Last data {ago(last)}</p></div>'
h+='<h2 style="font-size:16px">Recent gaps</h2><table>'
for a,b,r in gaps: h+=f"<tr><td>{iso(a)}</td><td>{(b-a)//1000}s</td><td>{e(r)}</td></tr>"
h+="</table><p class='s'>Gaps are flagged, never filled in. Coverage counts whole minutes with no feed.</p></body></html>"
open(f"{BASE}/site/index.html","w").write(h); print("ok",len(rows))
