"""SYNTHETIC sensitivity study (NOT evidence of edge): how bounds/variants respond to toxic-flow share. Shows the harness reports ranges."""
import sys; sys.path.insert(0, '.')
from pmbot import synth, params as P, ab
for inf in (0.0, 0.15, 0.4):
    ev = synth.gen(seed=11, hours=48, informed_frac=inf, jump_every_s=6 * 3600)
    sims = ab.run_variants(ev, dict(synth.MKT), 'strategy', ('wide', 'sole_maker', 'no_sole'))
    for n, (ps, op) in sims.items():
        a, b = ps.finish(), op.finish()
        print(f'informed={inf:.2f} {n:10} pess: fills={a["fills"]:3d} trade={a["trading_pnl_mark"]:8.2f} rew={a["reward_accrued"]:7.2f} total={a["total_pnl_incl_rewards"]:8.2f} | '
              f'opt: fills={b["fills"]:3d} total={b["total_pnl_incl_rewards"]:8.2f} | 30m markout pess={a["markout_sum"].get(1800,0):7.2f} kills={a["kills"]}')
