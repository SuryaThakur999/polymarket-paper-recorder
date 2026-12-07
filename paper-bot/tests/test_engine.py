import pytest
from pmbot import params as P, synth
from pmbot.engine import Sim, run_bounds
from pmbot.synth import MKT

def pp(**kw):
    p = dict(P.DEFAULTS); p.update(kw); return p

def book(ts, mid=0.5, depth=300):
    bids = [(round(mid - 0.005 - i * 0.01, 4), depth) for i in range(8)]
    asks = [(round(mid + 0.005 + i * 0.01, 4), depth) for i in range(8)]
    return ('book', ts, bids, asks)

T0 = 1_800_000_000.0

def quoted_sim(bound='pess', **kw):
    s = Sim(dict(MKT), pp(queue_share_cap=1.0, spread_frac=0.3, stale_s=30, **kw), bound)
    s.on_event(book(T0)); s.on_event(book(T0 + 6)); return s

def test_quotes_two_sided_after_latency():
    s = quoted_sim()
    live = [o for o in s.orders if o.cancel_at is None]
    assert {o.side for o in live} == {'B', 'S'}
    assert all(o.active_from > T0 for o in live)

def test_no_fill_at_touch_pessimistic_but_optimistic_may():
    for bound in ('pess', 'opt'):
        s = quoted_sim(bound)
        b = [o for o in s.orders if o.side == 'B' and o.cancel_at is None][0]
        for k in range(50):
            s.on_event(('trade', T0 + 10 + k * 0.01, b.price, 10000, 'SELL'))   # exactly at our price
        if bound == 'pess': assert s.fills == []
        else: assert len(s.fills) >= 1

def test_through_trade_fills_both_and_respects_latency():
    s = quoted_sim()
    b = [o for o in s.orders if o.side == 'B' and o.cancel_at is None][0]
    s.on_event(('trade', b.active_from - 0.01, b.price - 0.01, 50, 'SELL'))      # before active: no fill
    assert s.fills == []
    s.on_event(('trade', b.active_from + 0.01, b.price - 0.01, 50, 'SELL'))
    assert len(s.fills) == 1 and s.q == 50 and s.fills[0]['price'] == b.price

def test_cancel_latency_still_fillable():
    s = quoted_sim()
    b = [o for o in s.orders if o.side == 'B' and o.cancel_at is None][0]
    s.cancel_all(T0 + 7, 'x')
    s.on_event(('trade', T0 + 7.1, b.price - 0.01, 10, 'SELL'))                   # inside cancel latency -> fills
    assert len(s.fills) == 1

def test_queue_share_cap_blocks_naked_quoting():
    s = Sim(dict(MKT), pp(queue_share_cap=0.25, clip_shares=100, sole_maker_mode='off'), 'pess')
    # empty-ish book: levels thin => share would be >25% -> must step back or not quote
    thin = ('book', T0, [(0.49, 10), (0.48, 10)], [(0.51, 10), (0.52, 10)])
    s.on_event(thin); s.on_event(('book', T0 + 6) + thin[2:])
    for o in s.orders:
        ahead = dict(thin[2] if o.side == 'B' else thin[3]).get(o.price, 0)
        assert o.size / (o.size + ahead) <= 0.25 + 1e-9

def test_jump_kills_within_latency_budget():
    s = quoted_sim()
    s.on_event(book(T0 + 8, 0.5)); s.on_event(book(T0 + 9, 0.53))               # 3c (>2 ticks) in 1s
    assert any(k == 'KILL_JUMP' for _, k, _ in s.risk.log)
    live = [o for o in s.orders if o.cancel_at is None]
    assert live == []
    assert all(o.cancel_at - (T0 + 9) <= s.lat + 1e-9 for o in s.orders if o.cancel_at)
    s.on_event(book(T0 + 20, 0.53)); assert [o for o in s.orders if o.cancel_at is None] == []   # frozen 60s
    s.on_event(book(T0 + 80, 0.53)); assert [o for o in s.orders if o.cancel_at is None]

def test_connectivity_kill_on_gap():
    s = quoted_sim()
    s.on_event(book(T0 + 50))                                                      # 44s gap > 30s
    assert any(k == 'KILL_CONNECTIVITY' for _, k, _ in s.risk.log)

def test_toxic_markout_two_strikes_halts_epoch():
    s = quoted_sim(toxic_threshold=0.005, jump_min_ticks=50)
    now = T0 + 6
    for i in range(2):
        s.on_event(book(now + 1, 0.5)); s.on_event(book(now + 8, 0.5))
        b = [o for o in s.orders if o.side == 'B' and o.cancel_at is None and o.rem > 0]
        s.on_event(('trade', max(b[0].active_from, now + 8) + 0.1, b[0].price - 0.01, 10, 'SELL'))
        s.on_event(book(now + 20, 0.44))                       # price drifts 5+ cents after the fill: informed flow
        now += 40
    assert sum(1 for _, k, _ in s.risk.log if k == 'TOXIC_FILL') >= 2
    assert any(k == 'HALT' for _, k, _ in s.risk.log)

def test_inventory_cap_unwind_only_and_blackouts():
    m = dict(MKT, end_ts=T0 + 3 * 3600)
    s = Sim(m, pp(queue_share_cap=1.0, max_inv=200), 'pess')
    s.on_event(book(T0)); s.on_event(book(T0 + 6))
    assert s.risk.inv_cap(T0) == 50                                                # T-4h: cap x0.25
    s.on_event(book(T0 + 2 * 3600 + 1800 + 1)); s.on_event(book(T0 + 2 * 3600 + 1800 + 7))
    assert [o for o in s.orders if o.cancel_at is None] == []                      # T-1h: no quoting

def test_daily_loss_halt():
    s = quoted_sim(deployed_capital=10.0, daily_loss_frac=0.02, toxic_threshold=1.0)
    for k in range(5):
        b = [o for o in s.orders if o.side == 'B' and o.cancel_at is None and o.rem > 0]
        if b: s.on_event(('trade', T0 + 10 + k, b[0].price - 0.01, 100, 'SELL'))
    s.on_event(book(T0 + 11, 0.40)); s.on_event(book(T0 + 12, 0.40))
    assert s.gr.halted_day is not None

def test_bounds_ordered_and_deterministic():
    ev = synth.gen(seed=3, hours=6, informed_frac=0.3)
    p = pp(toxic_threshold=9, jump_bps=1e9, jump_min_ticks=1e9, max_inv=1e9, daily_loss_frac=1e9, markout_cooldown=False,
           epoch_tox_halt=False, pair_window_s=1e12, skew_coeff=0.0, queue_share_cap=1.0, stale_s=1e9)   # risk off: path-independent
    a = run_bounds(ev, dict(MKT), p); b = run_bounds(ev, dict(MKT), p)
    assert a[0].finish() == b[0].finish() and a[1].finish() == b[1].finish()
    assert a[1].finish()['fills'] >= a[0].finish()['fills']                        # optimistic fills >= pessimistic

def test_one_tick_flicker_is_not_a_jump():
    s = quoted_sim()
    s.on_event(book(T0 + 8, 0.50)); s.on_event(book(T0 + 9, 0.51))
    assert not any(k == 'KILL_JUMP' for _, k, _ in s.risk.log)

def test_epoch_tox_halt_is_wired_and_flattens():
    s = quoted_sim(toxic_threshold=1.0, epoch_tox_min_fills=1, jump_min_ticks=1000, markout_horizons=(5, 60))
    b = [o for o in s.orders if o.side == 'B' and o.cancel_at is None][0]
    s.on_event(('trade', b.active_from + 0.1, b.price - 0.01, 100, 'SELL'))
    s.on_event(book(T0 + 20, 0.45)); s.on_event(book(T0 + 80, 0.45))          # 5s and 60s markouts resolve negative
    assert any(k == 'HALT' and 'toxicity>reward' in d for _, k, d in s.risk.log)
    assert any(k == 'FORCE_EXIT' for _, k, _ in s.log) and abs(s.q) < 1e-9

def test_force_exit_walks_book_and_global_cap():
    s = quoted_sim(global_max_inv=50, max_inv=500)
    b = [o for o in s.orders if o.side == 'B' and o.cancel_at is None][0]
    s.on_event(('trade', b.active_from + 0.1, b.price - 0.01, 100, 'SELL')); assert s.q == 100
    s.on_event(book(T0 + 20)); s.on_event(book(T0 + 40))
    assert abs(s.q) < 1e-9 and s.fills[-1]['taker']

def test_t1h_flattens_inventory():
    m = dict(MKT, end_ts=T0 + 3600 * 5)
    s = Sim(m, pp(queue_share_cap=1.0, spread_frac=0.3, stale_s=1e9, markout_cooldown=False), 'pess')
    s.on_event(book(T0)); s.on_event(book(T0 + 6))
    b = [o for o in s.orders if o.side == 'B' and o.cancel_at is None][0]
    s.on_event(('trade', b.active_from + 0.1, b.price - 0.01, 30, 'SELL'))
    s.on_event(book(T0 + 4 * 3600 + 100)); s.on_event(book(T0 + 4 * 3600 + 110))
    assert abs(s.q) < 1e-9

def test_resolution_dispute_stands_down():
    s = quoted_sim()
    s.on_event(('resolution', T0 + 10, 'disputed')); s.on_event(book(T0 + 20)); s.on_event(book(T0 + 30))
    assert [o for o in s.orders if o.cancel_at is None] == []

def test_book_invalid_stops_sampling_and_quotes():
    s = quoted_sim()
    s.on_event(('book_invalid', T0 + 10)); n = s.samples
    s.on_event(('hb', T0 + 300)); assert s.samples == n and s.gap_minutes >= 1

def test_sole_maker_regime_vs_contested():
    thin = [(0.40, 5)], [(0.60, 5)]
    s = Sim(dict(MKT), pp(queue_share_cap=0.25, stale_s=1e9), 'pess')
    s.on_event(('book', T0, *thin)); s.on_event(('book', T0 + 6, *thin))
    live = [o for o in s.orders if o.cancel_at is None]
    assert live and all(o.size == max(MKT['min_size'], 50.0) and abs(o.price - 0.5) <= 0.035 * 0.97 for o in live)
    s2 = Sim(dict(MKT), pp(queue_share_cap=0.25, sole_maker_mode='off', stale_s=1e9), 'pess')
    s2.on_event(('book', T0, *thin)); s2.on_event(('book', T0 + 6, *thin))
    assert [o for o in s2.orders if o.cancel_at is None] == []

def test_reward_midpoint_includes_our_orders():
    from pmbot.rewards import sample_share
    r = sample_share([('B', 0.49, 100)], [(0.48, 100)], [(0.52, 100)], 3.0, 50)     # official mid .505 (our .49 is best bid), not .50
    assert r['mid'] == 0.505
    r2 = sample_share([('B', 0.49, 100)], [(0.48, 100)], [(0.52, 100)], 3.0, 50, mid=0.50)
    assert r['ours'] < r2['ours']

def test_dilution_two_one_sided_competitors_pooled_vs_split():
    from pmbot.rewards import sample_share
    # two one-sided competitors: pooled treats them as a two-sided maker (Qmin=max(min,max/3)=sum/2 here), split sums per-level Qmin/3
    cb, ca = [(0.49, 300)], [(0.51, 300)]
    r = sample_share([('B', 0.49, 100), ('S', 0.51, 100)], cb, ca, 3.5, 20, mid=0.5)
    assert r['comp'] != r['comp_split'] and r['comp_split'] < r['comp']
    assert r['share_split'] > r['share']
