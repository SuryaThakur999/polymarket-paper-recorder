import pytest
from pmbot.rewards import *

def test_score_formula():
    assert score(3.5, 0) == 1.0
    assert score(3.5, 3.5) == 0.0
    assert score(3.5, 1.75) == pytest.approx(0.25)
    assert score(3.5, 4) == 0.0

def test_qmin_c3_and_band():
    assert q_min(10, 0, 0.5) == pytest.approx(10 / 3)       # one-sided divided by c=3 inside band
    assert q_min(10, 0, 0.95) == 0.0                         # outside band: two-sided only
    assert q_min(10, 6, 0.5) == 6 and q_min(10, 2, 0.5) == pytest.approx(10 / 3)

def test_min_size_filter_and_share():
    bids = [(0.49, 100)]; asks = [(0.51, 100)]
    r = sample_share([('B', 0.49, 10), ('S', 0.51, 10)], bids, asks, 3.5, 20)   # below min size -> scores 0
    assert r['ours'] == 0 and r['share'] == 0
    r = sample_share([('B', 0.49, 100), ('S', 0.51, 100)], bids, asks, 3.5, 20)
    assert r['share'] == pytest.approx(0.5)                   # equal book -> half
    r = sample_share([('B', 0.49, 100), ('S', 0.51, 100)], [], [], 3.5, 20, mid=0.5)
    assert r['share'] == 1.0                                  # alone -> all

def test_epoch_floor_and_boundary():
    a = EpochAccrual(1440.0)                                  # $1 per minute at share 1
    t0 = 86400 * 100 + 86400 - 30 * 60
    for i in range(30): a.add(t0 + i * 60, 1.0)               # 30 min before midnight -> $30 day100
    for i in range(30): a.add(t0 + (30 + i) * 60, 0.01)       # next epoch: $0.30 -> below $1 floor
    a.add(t0 + 86400 + 1800, 1.0)                                    # closes day 101
    assert a.paid == pytest.approx(30.0) and a.forfeited == pytest.approx(0.30)
