"""Replay the phase-1 recorder (sqlite file or exported archive dir) through champion+challengers, both bounds. Usage: replay_recorder.py SRC"""
import sys, time, subprocess
sys.path.insert(0, '.')
from pmbot import loaders, ab, store
src = sys.argv[1]
out = store.connect('data/runs_recorder.sqlite')
rev = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
from pmbot import selection, verdict as V
champs = []
t_lo, t_hi, gap_min = None, None, 0
for m in loaders.markets_from_recorder(src):
    try:                                              # refresh rewards config every session (configs drift: rates/min_size change)
        fr = selection.refresh_rewards(m['condition_id'])
        if fr: m.update(rate_per_day=fr['rate_per_day'], v_cents=fr['v_cents'], min_size=fr['min_size'])
    except Exception as e: print('rewards refresh failed (using recorded config):', repr(e)[:60])
    ev = loaders.events_from_recorder(src, m['token'])
    nb = sum(e[0] == 'book' for e in ev); nt = sum(e[0] == 'trade' for e in ev); nh = sum(e[0] == 'hb' for e in ev)
    if nb < 2: print(m['question'][:45], 'too few books', nb); continue
    sims = ab.run_variants(ev, dict(m, max_book_age_s=120), 'strategy', ('sole_maker', 'wide', 'no_sole'))
    for name, (ps, op) in sims.items():
        for s in (ps, op): store.log_run(out, f'{m["token"][:8]}-{name}-{s.bound}', name, m['token'], s, s.p, rev, time.time())
    champs.append(sims['champion'][0])
    ts_ = [e[1] for e in ev if e[0] in ('book', 'trade')]
    if ts_: t_lo = min(ts_) if t_lo is None else min(t_lo, min(ts_)); t_hi = max(ts_) if t_hi is None else max(t_hi, max(ts_))
    a, b = sims['champion'][0].finish(), sims['champion'][1].finish()
    gap_min = max(gap_min, a['gap_minutes'])
    print(f'{m["question"][:45]:45} books={nb:4d} trades={nt} hb={nh} samples={a["samples"]} quoted={a["quoted_samples"]} gapmin={a["gap_minutes"]} '
          f'fills p/o={a["fills"]}/{b["fills"]} reward range p={a["reward_range"][0]:.3f}-{a["reward_range"][1]:.3f} share={a["avg_share_when_sampled"]:.3f} kills={a["kills"]}')

# observed span from the loaded events (was hard-coded to 12 minutes), minus flagged gap minutes
span_days = max(0.0, ((t_hi - t_lo) / 60.0 - gap_min) / 1440.0) if t_lo is not None else 0.0
print(f'observed span: {span_days:.3f} days (gap minutes excluded: {gap_min})')
print(V.verdict(champs, span_days))
