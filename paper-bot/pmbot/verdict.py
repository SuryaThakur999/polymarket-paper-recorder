"""Go/no-go verdict. The bar: PESSIMISTIC-bound trading PnL (spread capture net of adverse selection) > 0 with enough fills,
enough quoted time and enough days. Rewards are EXCLUDED from the verdict: at paper size they are ~0 (and the $1/day floor forfeits them).
Every PnL is printed next to fills and quoted_frac so "profitable" can never mean "never quoted"."""

MIN_FILLS, MIN_QUOTED, MIN_DAYS = 100, 0.2, 14


def verdict(pess_sims, days_observed):
    rows = []; fills = 0; pnl = 0.0; q = []
    for s in pess_sims:
        f = s.finish(); fills += f['fills']; pnl += f['verdict_pnl']; q.append(f['quoted_frac'])
        rows.append((s.m.get('question', s.m.get('token', '?'))[:40], f['fills'], round(f['quoted_frac'], 3), round(f['verdict_pnl'], 2),
                     round(min(f['pnl_if_yes'], f['pnl_if_no']), 2)))
    qf = sum(q) / len(q) if q else 0.0
    if days_observed < MIN_DAYS or fills < MIN_FILLS or qf < MIN_QUOTED:
        v = 'NO_VERDICT_INSUFFICIENT_DATA'
    else:
        v = 'GO_CANDIDATE' if pnl > 0 else 'NO_GO'
    return dict(verdict=v, pess_trading_pnl=pnl, fills=fills, quoted_frac=qf, days=days_observed, rows=rows,
                needs=dict(min_fills=MIN_FILLS, min_quoted=MIN_QUOTED, min_days=MIN_DAYS))
