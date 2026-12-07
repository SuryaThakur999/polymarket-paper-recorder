"""Polymarket liquidity-rewards estimator (published formula, docs.polymarket.com/programs/liquidity-rewards).

S(v,s) = ((v-s)/v)^2 * b      v = max incentive spread (cents), s = distance from adjusted midpoint (cents)
Q_one  = sum S*size over bids (side A);  Q_two = same over asks (side B)
Q_min  = max(min(Q1,Q2), max(Q1,Q2)/c) if midpoint in [0.10,0.90] else min(Q1,Q2)   (c = 3)
Sampled once per minute; reward = share of per-minute pool; epoch = UTC day; payout floor $1.
ASSUMPTION (flagged): the live book is aggregated per price level, so a level counts as one maker's order
for the min-size filter. Real competitor splitting is invisible; dilution is therefore approximate.
"""
from __future__ import annotations

C_SINGLE = 3.0
BAND_LO, BAND_HI = 0.10, 0.90
MIN_PAYOUT = 1.0


def adjusted_midpoint(bids, asks, min_size=0.0):
    """Midpoint of best bid / best ask whose size >= min_size (size-cutoff-adjusted midpoint)."""
    bb = [p for p, s in bids if s >= min_size]
    aa = [p for p, s in asks if s >= min_size]
    if not bb or not aa:
        bb = [p for p, s in bids if s > 0]
        aa = [p for p, s in asks if s > 0]
        if not bb or not aa:
            return None
    return (max(bb) + min(aa)) / 2.0


def score(v_cents: float, s_cents: float, b: float = 1.0) -> float:
    if v_cents <= 0 or s_cents < 0 or s_cents > v_cents:
        return 0.0
    return ((v_cents - s_cents) / v_cents) ** 2 * b


def q_sides(bids, asks, mid, v_cents, min_size):
    """Return (Q_one from bids, Q_two from asks)."""
    q1 = sum(score(v_cents, abs(mid - p) * 100) * s for p, s in bids if s >= min_size)
    q2 = sum(score(v_cents, abs(p - mid) * 100) * s for p, s in asks if s >= min_size)
    return q1, q2


def q_min(q1, q2, mid, c=C_SINGLE):
    if BAND_LO <= mid <= BAND_HI:
        return max(min(q1, q2), max(q1, q2) / c)
    return min(q1, q2)


def _merge(book, ours):
    d = dict(book)
    for p, s in ours: d[p] = d.get(p, 0.0) + s
    return sorted(d.items())


def sample_share(our_orders, comp_bids, comp_asks, v_cents, min_size, mid=None):
    """One per-minute sample. our_orders: [(side 'B'/'S', price, size)]. comp_*: visible book WITHOUT us (paper).
    The official midpoint is computed from the book INCLUDING our resting orders, so we merge ours in before taking it.
    Competitor dilution is reported two ways, neither a strict bound (per-maker order ownership is invisible):
      pooled : whole visible book treated as ONE maker (Qmin of pooled Q1/Q2)
      split  : every visible price level treated as its OWN maker (sum of per-level Qmin)
    Returns share (pooled) and share_split."""
    ob = [(p, s) for sd, p, s in our_orders if sd == 'B']; oa = [(p, s) for sd, p, s in our_orders if sd == 'S']
    if mid is None:
        mid = adjusted_midpoint(_merge(comp_bids, ob), _merge(comp_asks, oa), min_size)
    if mid is None:
        return dict(share=0.0, share_split=0.0, ours=0.0, comp=0.0, comp_split=0.0, q1=0.0, q2=0.0, mid=None)
    o1, o2 = q_sides(ob, oa, mid, v_cents, min_size)
    c1, c2 = q_sides(comp_bids, comp_asks, mid, v_cents, min_size)
    ours = q_min(o1, o2, mid); comp = q_min(c1, c2, mid)
    comp_split = sum(q_min(q_sides([(p, s)], [], mid, v_cents, min_size)[0], 0.0, mid) for p, s in comp_bids) + \
                 sum(q_min(0.0, q_sides([], [(p, s)], mid, v_cents, min_size)[1], mid) for p, s in comp_asks)
    f = lambda c: (ours / (ours + c) if ours + c > 0 else 0.0)
    return dict(share=f(comp), share_split=f(comp_split), ours=ours, comp=comp, comp_split=comp_split, q1=o1, q2=o2, mid=mid)


class EpochAccrual:
    """Per-UTC-day accrual with the $1 minimum payout. Samples = one per minute (1440/epoch)."""

    def __init__(self, rate_per_day: float):
        self.rate = rate_per_day
        self.per_sample = rate_per_day / 1440.0
        self.day = None
        self.accrued_today = 0.0
        self.samples_today = 0
        self.paid = 0.0           # settled, payout floor applied
        self.forfeited = 0.0      # accrued but below $1 floor
        self.history = []         # (day, accrued, paid)

    @staticmethod
    def utc_day(ts: float) -> int:
        return int(ts // 86400)

    def add(self, ts: float, share: float):
        d = self.utc_day(ts)
        if self.day is None:
            self.day = d
        while d > self.day:
            self._close()
            self.day += 1
        self.accrued_today += share * self.per_sample
        self.samples_today += 1

    def _close(self):
        a = self.accrued_today
        p = a if a >= MIN_PAYOUT else 0.0
        self.paid += p
        self.forfeited += (a - p)
        self.history.append((self.day, a, p))
        self.accrued_today = 0.0
        self.samples_today = 0

    def total_accrued(self):
        return sum(h[1] for h in self.history) + self.accrued_today

    def total_paid_if_closed_now(self):
        a = self.accrued_today
        return self.paid + (a if a >= MIN_PAYOUT else 0.0)
