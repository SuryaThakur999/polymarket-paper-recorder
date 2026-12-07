"""Rebuild status page, export data by UTC day (gz CSV), bundle source, deploy everything to Netlify (digest deploy). Public data only."""
import os, sqlite3, csv, gzip, json, time, hashlib, tarfile, secrets, sys, io, requests, datetime as dt, logging
BASE="/home/sandbox/pmrec"; SITE=f"{BASE}/site"; ST=f"{BASE}/state"
TOKF="/home/sandbox/.vault/netlify-personal-access-token-rb-games-adcbcd/password"
tok=open(TOKF).read().strip(); H={"Authorization":f"Bearer {tok}"}; API="https://api.netlify.com/api/v1"
logging.basicConfig(filename=f"{BASE}/logs/publish.log",level=logging.INFO,format="%(asctime)sZ %(message)s")
def tokpath():
    p=f"{ST}/archive_token"
    if not os.path.exists(p): open(p,"w").write(secrets.token_hex(8))
    return open(p).read().strip()
AR=f"{SITE}/a-{tokpath()}"; os.makedirs(AR,exist_ok=True)
# 1. status page
os.system(f"python3 {BASE}/status_page.py >/dev/null")
# 2. exports
c=sqlite3.connect(f"file:{BASE}/data/pmrec.sqlite?mode=ro",uri=True,timeout=30)
today=dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d")
def day_ms(d): t=dt.datetime.strptime(d,"%Y%m%d").replace(tzinfo=dt.timezone.utc); return int(t.timestamp()*1000), int(t.timestamp()*1000)+86400000
def dump(q,args,path):
    cur=c.execute(q,args); tmp=path+".tmp"
    with gzip.open(tmp,"wt",newline="") as f:
        w=csv.writer(f); w.writerow([d[0] for d in cur.description]); n=0
        for r in cur: w.writerow(r); n+=1
    os.replace(tmp,path); return n
for tbl,col in (("raw_events","recv_ms"),("book_snapshots","recv_ms"),("trades","ts_ms")):
    lo,hi=c.execute(f"select min({col}),max({col}) from {tbl}").fetchone()
    if lo is None: continue
    d=dt.datetime.fromtimestamp(lo/1000,dt.timezone.utc).date()
    while d<=dt.datetime.fromtimestamp(hi/1000,dt.timezone.utc).date():
        ds=d.strftime("%Y%m%d"); p=f"{AR}/{tbl}_{ds}.csv.gz"
        if ds==today or not os.path.exists(p):
            a,b=day_ms(ds); dump(f"select * from {tbl} where {col}>=? and {col}<?",(a,b),p)
        d+=dt.timedelta(days=1)
for tbl in ("markets","sessions","ws_conns","gaps","gap_minutes"): dump(f"select * from {tbl}",(),f"{AR}/{tbl}.csv.gz")
# 3. source bundle
with tarfile.open(f"{AR}/source.tar.gz","w:gz") as t:
    for f in ("recorder.py","select_markets.py","pick.py","run_forever.sh","health.sh","ensure_running.sh","publish.py","status_page.py","README.md"):
        if os.path.exists(f"{BASE}/{f}"): t.add(f"{BASE}/{f}",arcname=f)
    t.add(f"{ST}/markets.json",arcname="state/markets.json"); t.add(f"{ST}/candidates.json",arcname="state/candidates.json")
# archive index
files=sorted(os.listdir(AR))
open(f"{AR}/index.html","w").write("<!doctype html><meta name=viewport content='width=device-width'><body style='font:15px system-ui;padding:14px'><h1>Recorder archive</h1><p>Public market data, gz CSV per UTC day. Source in source.tar.gz.</p><ul>"+"".join(f"<li><a href='{f}'>{f}</a> ({os.path.getsize(f'{AR}/{f}')//1024} KB)</li>" for f in files if f!="index.html")+"</ul>")
# 4. deploy
sid=open(f"{ST}/netlify_site_id").read().strip() if os.path.exists(f"{ST}/netlify_site_id") else None
if not sid:
    name="pm-paper-recorder-"+secrets.token_hex(3)
    r=requests.post(f"{API}/sites",headers=H,json={"name":name},timeout=30); r.raise_for_status(); s=r.json(); sid=s["id"]
    open(f"{ST}/netlify_site_id","w").write(sid); open(f"{ST}/netlify_url","w").write(s.get("ssl_url") or s["url"])
files={}
for root,_,fs in os.walk(SITE):
    for f in fs:
        p=os.path.join(root,f); files["/"+os.path.relpath(p,SITE)]=(p,hashlib.sha1(open(p,"rb").read()).hexdigest())
r=requests.post(f"{API}/sites/{sid}/deploys",headers=H,json={"files":{k:v[1] for k,v in files.items()}},timeout=60); r.raise_for_status(); d=r.json()
for k in d.get("required",[]):
    pass
req=set(d.get("required",[]))
for path,(p,sha) in files.items():
    if sha in req:
        rr=requests.put(f"{API}/deploys/{d['id']}/files{path}",headers={**H,"Content-Type":"application/octet-stream"},data=open(p,"rb").read(),timeout=300); rr.raise_for_status()
for _ in range(30):
    st=requests.get(f"{API}/deploys/{d['id']}",headers=H,timeout=30).json()
    if st.get("state") in ("ready","error"): break
    time.sleep(2)
logging.info("deploy %s state=%s files=%d uploaded=%d",d["id"],st.get("state"),len(files),len(req))
print(st.get("state"),open(f"{ST}/netlify_url").read(),f"/a-{tokpath()}/")
