"""Risk layer (design doc: pm-bot-risk-layer). Pure state machine; engine asks it before quoting and tells it about events.
NOTE on doc ambiguity: the doc writes edge = fair - fill.price (toxic if > threshold), which has the sign of a GOOD buy.
We implement toxicity as the ADVERSE distance: how far through our price the trade printed (buy: our_price - trade_price)."""
from collections import deque


class MarketRisk:
    def __init__(self, p, end_ts=None, tick=0.01):
        self.p = p; self.tick = tick
        self.end_ts = end_ts
        self.freeze_until = 0.0
        self.halted_reason = None        # permanent for the run/epoch until review
        self.halt_day = None
        self.toxic_times = deque()
        self.widen_until = 0.0
        self.mids = deque()              # (ts, mid)
        self.last_event_ts = None
        self.markout_sum_day = {}        # day -> sum of 30m markouts (value units)
        self.cooldown_day = None
        self.log = []                    # (ts, kind, detail)

    def _l(self, ts, kind, detail=''):
        self.log.append((ts, kind, detail))

    # ---- inputs
    def on_event_time(self, ts):
        """Connectivity kill: returns True if stream was stale (gap > stale_s) before this event."""
        stale = self.last_event_ts is not None and ts - self.last_event_ts > self.p['stale_s']
        self.last_event_ts = ts
        if stale:
            self.freeze_until = max(self.freeze_until, ts)   # requote only after fresh book (this event)
            self._l(ts, 'KILL_CONNECTIVITY', 'gap>%ss' % self.p['stale_s'])
        return stale

    def on_mid(self, ts, mid):
        """Jump detector: mid move > jump_bps within jump_window_s. True => cancel all + freeze."""
        self.mids.append((ts, mid))
        w = self.p['jump_window_s']
        while self.mids and self.mids[0][0] < ts - w:
            self.mids.popleft()
        lo = min(m for _, m in self.mids); hi = max(m for _, m in self.mids)
        ref = max(1e-9, (hi + lo) / 2)
        # threshold = max(bps, N ticks): a 30 bps move at mid 0.5 is 0.0015 < 1 tick, so pure bps fires on every tick flicker
        thr = max(self.p['jump_bps'] * ref / 1e4, self.p['jump_min_ticks'] * self.tick)
        if (hi - lo) > thr:
            self.freeze_until = ts + self.p['jump_freeze_s']
            self.mids.clear(); self.mids.append((ts, mid))
            self._l(ts, 'KILL_JUMP', '%.1fbps' % ((hi - lo) / ref * 1e4))
            return True
        return False

    def on_fill(self, ts, adverse):
        """Toxicity gate. Returns True => cancel all + short freeze."""
        p = self.p
        if adverse > p['toxic_threshold']:
            self.freeze_until = max(self.freeze_until, ts + p['toxic_cooldown_s'])
            self.widen_until = ts + p['toxic_halve_s']
            self.toxic_times.append(ts)
            while self.toxic_times and self.toxic_times[0] < ts - p['toxic_window_s']:
                self.toxic_times.popleft()
            self._l(ts, 'TOXIC_FILL', '%.4f' % adverse)
            if len(self.toxic_times) >= 2:
                self.halt(ts, 'two toxic fills in 10min: stand down for epoch', day=int(ts // 86400))
            return True
        return False

    def on_markout(self, ts, horizon, value):
        if horizon == max(self.p['markout_horizons']) and self.p['markout_cooldown']:
            d = int(ts // 86400)
            self.markout_sum_day[d] = self.markout_sum_day.get(d, 0.0) + value
            if self.markout_sum_day[d] < 0:
                self.cooldown_day = d
                self._l(ts, 'MARKOUT_COOLDOWN', '%.4f' % self.markout_sum_day[d])

    def halt(self, ts, reason, day=None, permanent=False):
        self.halted_reason = reason
        self.halt_day = None if permanent else (day if day is not None else int(ts // 86400))
        self._l(ts, 'HALT', reason)

    def set_resolution_state(self, ts, state):
        """UMA: 'proposed' (2h challenge) or 'disputed' (4-6 days): stand down, no quoting. 'cleared' lifts it."""
        if state in ('proposed', 'disputed'):
            self.halt(ts, 'resolution_' + state, permanent=True)
        elif state == 'cleared' and (self.halted_reason or '').startswith('resolution_'):
            self.halted_reason = None; self._l(ts, 'RESOLUTION_CLEARED', '')

    def epoch_tox_check(self, ts, adverse_loss, reward, realized_spread, n_fills=10**9):
        if n_fills < self.p['epoch_tox_min_fills']:
            return False
        if self.p['epoch_tox_halt'] and adverse_loss > reward + realized_spread and adverse_loss > 0:
            self.halt(ts, 'toxicity>reward epoch', permanent=True)
            return True
        return False

    # ---- outputs
    def time_to_end(self, ts):
        return None if self.end_ts is None else self.end_ts - ts

    def inv_cap(self, ts):
        t = self.time_to_end(ts)
        cap = self.p['max_inv']
        if t is not None and t <= self.p['blackout_t4h_s']:
            cap *= self.p['blackout_t4h_frac']
        return cap

    def allow(self, ts, mid):
        """(ok, reason). ok False => no resting orders."""
        p = self.p
        day = int(ts // 86400)
        if self.halted_reason and (self.halt_day is None or self.halt_day == day):
            return False, 'halted:' + self.halted_reason
        if ts < self.freeze_until:
            return False, 'frozen'
        if self.cooldown_day == day - 0 and self.cooldown_day is not None and p['markout_cooldown']:
            return False, 'markout_cooldown'
        t = self.time_to_end(ts)
        if t is not None and t <= p['blackout_t1h_s']:
            return False, 'blackout_T-1h'
        if mid is None or not (p['mid_lo'] <= mid <= p['mid_hi']):
            return False, 'mid_out_of_band'
        return True, ''

    def spread_mult(self, ts):
        return self.p['toxic_widen'] if ts < self.widen_until else 1.0

    def size_mult(self, ts):
        return 0.5 if ts < self.widen_until else 1.0


class GlobalRisk:
    def __init__(self, p):
        self.p = p
        self.positions = {}              # token -> |net position|; shared across markets when one GlobalRisk is passed to every Sim
        self.day = None
        self.day_start_equity = None
        self.halted_day = None
        self.log = []

    def check_daily_loss(self, ts, equity):
        d = int(ts // 86400)
        if d != self.day:
            self.day, self.day_start_equity = d, equity
        limit = self.p['daily_loss_frac'] * self.p['deployed_capital']
        if self.day_start_equity - equity > limit and self.halted_day != d:
            self.halted_day = d
            self.log.append((ts, 'KILL_DAILY_LOSS', '%.2f' % (self.day_start_equity - equity)))
            return True
        return False

    def halted(self, ts):
        return self.halted_day == int(ts // 86400)

    def update_pos(self, token, q):
        self.positions[token] = abs(q)

    def over_cap(self):
        return sum(self.positions.values()) > self.p['global_max_inv']
