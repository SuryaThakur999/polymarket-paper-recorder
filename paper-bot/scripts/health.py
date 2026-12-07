"""Daily health: capture freshness, gap count, session count. Exit 1 if unhealthy. Usage: health.py capture.sqlite [max_age_s]"""
import sqlite3, sys, time
db = sys.argv[1]; mx = float(sys.argv[2]) if len(sys.argv) > 2 else 120
c = sqlite3.connect(db)
last, n = c.execute('select max(ts), count(*) from raw').fetchone()
g = c.execute('select count(*) from gaps').fetchone()[0]
age = time.time() - (last or 0)
print(f'raw={n} last_msg_age={age:.0f}s gaps={g} sessions={c.execute("select count(*) from sessions").fetchone()[0]}')
sys.exit(0 if age <= mx else 1)
