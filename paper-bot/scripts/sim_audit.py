"""Simulator audit (monthly). Invariants that must hold regardless of data; plus an explicit list of what CANNOT be audited
without real orders (queue position, latency, taker-delay, hidden competitor splitting)."""
import sys; sys.path.insert(0, '.')
from pmbot import synth, params as P
from pmbot.engine import run_bounds
PERM = dict(P.load('strategy'), toxic_threshold=9, jump_bps=1e9, jump_min_ticks=1e9, max_inv=1e9, daily_loss_frac=1e9,
            markout_cooldown=False, epoch_tox_halt=False, pair_window_s=1e12, skew_coeff=0.0, queue_share_cap=1.0, stale_s=1e9)
bad = []   # risk layer disabled so quoting is path-independent and the two fill bounds are comparable
for seed in range(5):
    ev = synth.gen(seed=seed, hours=12, informed_frac=0.2)
    ps, op = run_bounds(ev, dict(synth.MKT), PERM)
    a, b = ps.finish(), op.finish()
    if b['fills'] < a['fills']: bad.append((seed, 'opt fills < pess fills'))
    if any(f['price'] == f['trade_price'] for f in ps.fills if not f['taker']): bad.append((seed, 'pessimistic filled at touch'))
    if any(f['adverse'] <= 0 for f in ps.fills if not f['taker']): bad.append((seed, 'pess fill not strictly through'))
    if abs(ps.q) > ps.p['max_inv'] + ps.m['min_size'] + ps.p['clip_shares']: bad.append((seed, 'inventory blow-through'))
    if a['reward_paid_$1floor'] > a['reward_accrued'] + 1e-9: bad.append((seed, 'paid > accrued'))
viol = 0
for seed in range(10):                                  # risk ON: ordering is path dependent; MEASURE it
    ev = synth.gen(seed=seed, hours=12, informed_frac=0.3); p_, o_ = run_bounds(ev, dict(synth.MKT), P.load('strategy'))
    viol += o_.finish()['verdict_pnl'] < p_.finish()['verdict_pnl']
print(f'risk ON: OPT trading PnL < PESS trading PnL in {viol}/10 synthetic tapes (so PESS is NOT a PnL lower bound; fill-count ordering only holds with risk off)')
print('AUDIT', 'FAIL' if bad else 'PASS', bad)
print('NOT AUDITABLE without live/real fills: true queue position, true latency, taker delay, competitor order splitting, fee changes.')
sys.exit(1 if bad else 0)
