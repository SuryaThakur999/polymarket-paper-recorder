"""Replay a capture through champion+challengers, both bounds, log to SQLite, export Parquet. Usage: replay.py capture.sqlite"""
import sys, json, sqlite3, time, subprocess
sys.path.insert(0, '.')
from pmbot import loaders, ab, store, params as P
db = sys.argv[1]
c = sqlite3.connect(db)
mk = [json.loads(m) for (m,) in c.execute('select meta from markets') if m]
out = store.connect('data/runs.sqlite')
rev = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
rows = []
for m in mk:
    ev = loaders.events_from_capture(db, m['token'])
    nb = sum(e[0] == 'book' for e in ev); nt = sum(e[0] == 'trade' for e in ev)
    if nb < 2:
        print(m['question'][:50], 'too few books', nb); continue
    mkt = dict(m, max_book_age_s=120)
    sims = ab.run_variants(ev, mkt, 'strategy', ('wide', 'sole_maker', 'tight'))
    for name, (ps, op) in sims.items():
        for s in (ps, op):
            store.log_run(out, f'{m["token"][:8]}-{name}-{s.bound}', name, m['token'], s, s.p, rev, time.time())
    span = (ev[-1][1] - ev[0][1]) / 60
    for name, (ps, op) in sims.items():
        a, b = ps.finish(), op.finish()
        print(f'{m["question"][:42]:42} {name:10} span={span:4.1f}m books={nb} trades={nt} fills pess/opt={a["fills"]}/{b["fills"]} '
              f'reward={a["reward_accrued"]:.4f}/{b["reward_accrued"]:.4f} share={a["avg_share_when_sampled"]:.2f} gaps={a["gap_minutes"]}')
print(store.export_parquet('data/runs.sqlite', 'data/parquet'))
