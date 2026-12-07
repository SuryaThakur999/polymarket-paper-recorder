#!/bin/bash
# status + revive. Run: bash /home/sandbox/pmrec/health.sh
cd /home/sandbox/pmrec
age=$(python3 -c "import json,time;d=json.load(open('state/checkpoint.json'));print(int(time.time()-d['updated_ms']/1000))" 2>/dev/null || echo 99999)
if [ "$age" -gt 60 ]; then echo "STALE checkpoint age=${age}s (box may have been paused; process alive: $(pgrep -f '[r]ecorder.py' | head -1))"; fi
./ensure_running.sh
python3 - <<'PY'
import json,sqlite3,time
d=json.load(open('state/checkpoint.json'));c=sqlite3.connect('data/pmrec.sqlite')
print("ckpt_age_s",int(time.time()-d['updated_ms']/1000),"ws_up",d['stats']['ws_up'],"reconnects",d['stats']['reconnects'],d['counts'])
print("gaps",c.execute("select count(*),coalesce(sum(end_ms-start_ms),0)/1000 from gaps").fetchone())
PY
tail -2 logs/publish.log 2>/dev/null
