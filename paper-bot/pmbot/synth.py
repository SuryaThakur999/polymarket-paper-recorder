"""SYNTHETIC market generator. For plumbing/regression tests and kill-switch drills ONLY. Results from it are NOT evidence of edge.
informed_frac: share of trades that precede a price move against the maker (adverse selection knob)."""
import random, math


def gen(seed=0, hours=24, mid0=0.5, informed_frac=0.1, jump_every_s=None, t0=1_800_000_000.0, book_every=2.0,
        trade_rate=1 / 90.0, comp_depth=300.0, tick=0.01):
    r = random.Random(seed)
    ev = []; mid = mid0; t = t0; end = t0 + hours * 3600
    next_trade = t + r.expovariate(trade_rate)
    next_jump = t + (jump_every_s or 1e18)
    pending = []                                   # (time, new_mid) informed moves
    while t < end:
        t += book_every
        while pending and pending[0][0] <= t:
            mid = pending.pop(0)[1]
        if t >= next_jump:
            mid = min(0.9, max(0.1, mid + r.choice([-1, 1]) * 0.05)); next_jump = t + jump_every_s
        mid = min(0.88, max(0.12, mid + r.gauss(0, 0.0005)))
        bb = round(round((mid - 0.005) / tick) * tick, 4); ba = round(bb + tick, 4)
        bids = [(round(bb - i * tick, 4), comp_depth * (0.6 + 0.4 * r.random()) * (1 + i * 0.5)) for i in range(8)]
        asks = [(round(ba + i * tick, 4), comp_depth * (0.6 + 0.4 * r.random()) * (1 + i * 0.5)) for i in range(8)]
        ev.append(('book', t, bids, asks))
        while next_trade <= t:
            side = r.choice(['BUY', 'SELL']); size = r.choice([20, 50, 100, 200])
            depth = r.choice([0, 1, 2, 3])
            px = round((bb - depth * tick) if side == 'SELL' else (ba + depth * tick), 4)
            ev.append(('trade', next_trade, px, size, side))
            if r.random() < informed_frac:
                mv = 0.02 * (-1 if side == 'SELL' else 1) * r.choice([1, 2])
                pending.append((next_trade + 20, min(0.9, max(0.1, mid + mv))))
            next_trade += r.expovariate(trade_rate)
    return sorted(ev, key=lambda e: e[1])


MKT = dict(token='SYN', rate_per_day=50.0, v_cents=3.5, min_size=20.0, tick=0.01, end_ts=None, max_book_age_s=120)
