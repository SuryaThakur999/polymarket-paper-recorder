"""Shadow A/B harness: champion + up to 3 challengers over the SAME event stream, both fill bounds, paired daily stats."""
import math
from . import params as P
from .engine import run_bounds


def run_variants(events, mkt, strategy_dir, challengers=(), seed=1):
    assert len(challengers) <= 3, 'max 3 challengers'
    out = {}
    for name in ('champion',) + tuple(challengers):
        p = P.load(strategy_dir, None if name == 'champion' else name)
        out[name] = run_bounds(events, mkt, p, seed)
    return out


def daily_pnl(sim, with_rewards=False):
    """Per-UTC-day PnL series (mark-to-mid at fill-time deltas + accrued rewards). Fill pnl uses mid at +30m markout when
    available (honest of adverse selection), else 0, plus reward accrual per epoch."""
    d = {}
    byfill = {}
    for i, h, v in sim.markouts:
        if h == max(sim.p['markout_horizons']): byfill[i] = v
    for i, f in enumerate(sim.fills):
        day = int(f['ts'] // 86400)
        d[day] = d.get(day, 0.0) + byfill.get(i, 0.0)
    if not with_rewards:
        return d                                   # ONE PnL definition: fill markouts (30m), rewards excluded (they are ~0 at our size)
    for day, acc, paid in sim.acc.history + ([(sim.acc.day, sim.acc.accrued_today, 0)] if sim.acc.day is not None else []):
        d[day] = d.get(day, 0.0) + acc
    return d


def paired_test(champ_days, chall_days, min_days=7):
    days = sorted(set(champ_days) | set(chall_days))
    diffs = [chall_days.get(x, 0.0) - champ_days.get(x, 0.0) for x in days]
    n = len(diffs)
    if n < min_days:
        return dict(n=n, verdict='INSUFFICIENT_DATA', mean_diff=(sum(diffs) / n if n else 0.0))
    m = sum(diffs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in diffs) / (n - 1)) or 1e-12
    se = sd / math.sqrt(n); lo = m - 2.0 * se; hi = m + 2.0 * se
    verdict = 'PROMOTE' if lo > 0 else ('KILL' if hi < 0 else 'KEEP_RUNNING')
    return dict(n=n, mean_diff=m, ci95_approx=(lo, hi), verdict=verdict)


def promote_gate(champ_pess, chall_pess, min_days=7, min_fills=30, min_quoted_frac=0.2):
    """CODE gate for promotion (not docs-only). Uses the pessimistic bound, ONE PnL definition (30m-markout trading PnL, rewards excluded).
    Refuses to promote on thin evidence or a challenger that mostly sat idle."""
    cf, hf = champ_pess.finish(), chall_pess.finish()
    why = []
    if hf['fills'] < min_fills: why.append(f'challenger fills {hf["fills"]} < {min_fills}')
    if hf['quoted_frac'] < min_quoted_frac: why.append(f'challenger quoted_frac {hf["quoted_frac"]:.2f} < {min_quoted_frac}')
    t = paired_test(daily_pnl(champ_pess), daily_pnl(chall_pess), min_days)
    if why or t['verdict'] != 'PROMOTE':
        return dict(promote=False, reasons=why, test=t)
    return dict(promote=True, reasons=[], test=t)
