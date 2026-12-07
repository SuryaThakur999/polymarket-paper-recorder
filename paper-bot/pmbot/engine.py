"""Paper engine: event-driven, one token (YES) per market, two-sided quotes inside the reward band.
Two fill bounds run as separate Sim instances over the SAME events (see run_bounds):
  PESSIMISTIC: fill only when a trade prints STRICTLY THROUGH our price after the latency delay; never at touch.
  OPTIMISTIC : trades at our price consume a random queue-ahead (U(0,1) x displayed size at placement) then fill us;
               through-trades fill us. Still latency-delayed.
Events (tuples): ('book', ts, bids, asks)  bids/asks = [(price,size)] full book ;  ('trade', ts, price, size, taker_side)
"""
import random
from .rewards import sample_share, adjusted_midpoint, EpochAccrual
from .risk import MarketRisk, GlobalRisk


class Order:
    __slots__ = ('side', 'price', 'size', 'rem', 'active_from', 'cancel_at', 'queue_ahead', 'placed', 'qshare')

    def __init__(self, side, price, size, ts, lat, qa, qshare=1.0):
        self.qshare = qshare
        self.side, self.price, self.size, self.rem = side, price, size, size
        self.placed, self.active_from, self.cancel_at, self.queue_ahead = ts, ts + lat, None, qa

    def live(self, ts):
        return ts >= self.active_from and (self.cancel_at is None or ts < self.cancel_at)


class Sim:
    def __init__(self, mkt, p, bound='pess', seed=1, gr=None):
        assert bound in ('pess', 'opt')
        self.m, self.p, self.bound = mkt, p, bound
        self.rng = random.Random(seed)
        self.risk = MarketRisk(p, mkt.get('end_ts'), mkt.get('tick', 0.01))
        self.gr = gr or GlobalRisk(p)
        self.lat = p['latency_ms'] / 1000.0
        self.orders = []
        self.bids = []; self.asks = []; self.mid = None
        self.last_book_ts = None; self.last_req = -1e18
        self.q = 0.0; self.cash = 0.0; self.fills = []; self.markouts = []; self.pending_mo = []
        self.acc = EpochAccrual(mkt['rate_per_day']); self.acc_split = EpochAccrual(mkt['rate_per_day'])
        self.book_valid = False; self.gains_day = {}; self.fills_day = {}; self.epoch_halts = 0
        self.share_sum = 0.0; self.samples = 0; self.gap_minutes = 0; self.quoted_samples = 0
        self.next_sample = None; self.sample_off = {}
        self.last_fill = {}; self.entry_ts = None
        self.adverse_loss_day = {}; self.spread_pnl = 0.0
        self.log = []; self.kills = 0
        self.last_trade_price = None

    # ---------------- helpers
    def _tick(self):
        return self.m.get('tick', 0.01)

    def _rnd(self, x):
        t = self._tick(); return round(round(x / t) * t, 4)

    def equity(self):
        mid = self.mid if self.mid is not None else 0.0
        return self.cash + self.q * mid

    def cancel_all(self, ts, why):
        for o in self.orders:
            if o.cancel_at is None:
                o.cancel_at = ts + self.lat
        self.log.append((ts, 'CANCEL_ALL', why))

    def _live_now(self, ts):
        return [o for o in self.orders if o.cancel_at is None or ts < o.cancel_at]

    # ---------------- sampling (per-minute, random offset, interleaved with events)
    def _sampling(self, ts):
        if self.next_sample is None:
            base = int(ts // 60) * 60
            self.next_sample = base + 60 + self._off(base + 60)
            return
        while self.next_sample <= ts:
            st = self.next_sample
            hb = self.risk.last_event_ts
            stale = (not self.book_valid or self.last_book_ts is None or hb is None or st - hb > self.m.get('max_book_age_s', 120)
                     or st - self.last_book_ts > self.m.get('max_book_stale_s', 900))
            if stale:
                self.gap_minutes += 1
            else:
                self._take_sample(st)
            nb = int(st // 60) * 60 + 60
            self.next_sample = nb + self._off(nb)

    def _off(self, minute_start):
        if minute_start not in self.sample_off:
            self.sample_off[minute_start] = self.rng.uniform(0, 60)
        return self.sample_off[minute_start]

    def _take_sample(self, st):
        live = [(o.side, o.price, o.rem) for o in self.orders if o.live(st) and o.rem > 0]
        r = sample_share(live, self.bids, self.asks, self.m['v_cents'], self.m['min_size'], mid=None)
        self.samples += 1
        if live:
            self.quoted_samples += 1
        self.share_sum += r['share']
        self.acc.add(st, r['share']); self.acc_split.add(st, r['share_split'])

    # ---------------- events
    def on_event(self, ev):
        ts = ev[1]
        self._sampling(ts)
        stale = self.risk.on_event_time(ts)
        if stale:
            self.cancel_all(ts, 'stale'); self.kills += 1
        if ev[0] == 'book_invalid':                  # recorded gap: pre-gap book is untrustworthy until a fresh full book arrives
            self.book_valid = False; self.cancel_all(ts, 'book_invalid'); return
        if ev[0] == 'resolution':
            self.risk.set_resolution_state(ts, ev[2]); self.cancel_all(ts, 'resolution_' + ev[2]); return
        if ev[0] == 'hb':
            return                                   # stream heartbeat: liveness only (quiet books are legitimately silent)
        if ev[0] == 'book':
            self._on_book(ts, ev[2], ev[3])
        else:
            self._on_trade(ts, ev[2], ev[3], ev[4])

    def _on_book(self, ts, bids, asks):
        # remove OUR resting size from the visible book is impossible without the venue; the recorded book is the
        # world WITHOUT us (we are paper). So competitors == recorded book. Good: dilution uses the clean book.
        self.bids = sorted(((p, s) for p, s in bids if s > 0), reverse=True)
        self.asks = sorted((p, s) for p, s in asks if s > 0)
        self.last_book_ts = ts; self.book_valid = True
        mid = adjusted_midpoint(self.bids, self.asks, 0.0)
        self.mid = mid
        self._resolve_markouts(ts)
        if mid is None:
            return
        if self.risk.on_mid(ts, mid):
            self.cancel_all(ts, 'jump'); self.kills += 1
        if self.gr.check_daily_loss(ts, self.equity() + 0.0):
            self.cancel_all(ts, 'daily_loss'); self.kills += 1; self.force_exit(ts, 'daily_loss')
        self._maybe_requote(ts)

    def _on_trade(self, ts, price, size, side):
        self.last_trade_price = price
        left = size                                  # one print can only fill ONE trade-size worth across all our orders
        for o in self.orders:
            if o.rem <= 0 or not o.live(ts):
                continue
            hit = False; through = False
            if o.side == 'B' and side == 'SELL':
                if price < o.price: hit = through = True
                elif price == o.price: hit = True
            elif o.side == 'S' and side == 'BUY':
                if price > o.price: hit = through = True
                elif price == o.price: hit = True
            if not hit:
                continue
            avail = left
            if not through:
                if self.bound == 'pess':
                    continue                         # never fill at touch
                take = min(avail, o.queue_ahead)      # optimistic: consume queue first
                o.queue_ahead -= take; avail -= take
            if avail <= 0:
                continue
            q = min(o.rem, avail)
            left -= q if through else q
            self._fill(ts, o, q, price)
        self.orders = [o for o in self.orders if o.rem > 0 and (o.cancel_at is None or ts < o.cancel_at + 3600)]

    def _fill(self, ts, o, q, trade_price):
        o.rem -= q
        sgn = 1 if o.side == 'B' else -1
        self.q += sgn * q
        self.cash -= sgn * q * o.price
        adverse = (o.price - trade_price) * sgn
        mid0 = self.mid
        self.fills.append(dict(ts=ts, side=o.side, price=o.price, size=q, trade_price=trade_price, mid=mid0,
                               adverse=adverse, q_after=self.q, qshare=o.qshare, taker=False))   # 'adverse' = sweep depth, NOT adverse selection (see markouts)
        self.gr.update_pos(self.m.get('token', '?'), self.q)
        d = int(ts // 86400)
        for h in self.p['markout_horizons']:
            self.pending_mo.append((ts + h, h, len(self.fills) - 1))
        if self.q != 0 and self.entry_ts is None:
            self.entry_ts = ts
        if abs(self.q) < 1e-9:
            self.entry_ts = None
        self.last_fill[o.side] = o.price
        self.fills_day[d] = self.fills_day.get(d, 0) + 1
        if abs(self.q) > self.risk.inv_cap(ts):
            self.cancel_all(ts, 'inventory_breach'); self.kills += 1   # unwind-only handled in requote

    def _resolve_markouts(self, ts):
        keep = []
        for due, h, i in self.pending_mo:
            if ts >= due and self.mid is not None:
                f = self.fills[i]; sgn = 1 if f['side'] == 'B' else -1
                v = (self.mid - f['price']) * sgn * f['size']
                self.markouts.append((i, h, v))
                self.risk.on_markout(ts, h, v)
                hs = self.p['markout_horizons']; day = int(ts // 86400)
                if h == min(hs):                      # post-fill drift against us within seconds = informed flow
                    if self.risk.on_fill(ts, -v / max(f['size'], 1e-9)):
                        self.cancel_all(ts, 'toxic'); self.kills += 1
                if h == max(hs):
                    if v < 0: self.adverse_loss_day[day] = self.adverse_loss_day.get(day, 0.0) + (-v)
                    else: self.gains_day[day] = self.gains_day.get(day, 0.0) + v
                    if self.risk.epoch_tox_check(ts, self.adverse_loss_day.get(day, 0.0), self.acc.accrued_today,
                                                 self.gains_day.get(day, 0.0), self.fills_day.get(day, 0)):
                        self.cancel_all(ts, 'epoch_toxicity'); self.kills += 1; self.epoch_halts += 1; self.force_exit(ts, 'epoch_toxicity')
            else:
                keep.append((due, h, i))
        self.pending_mo = keep

    # ---------------- quoting
    def _maybe_requote(self, ts):
        p = self.p
        if ts - self.last_req < p['requote_min_s']:
            return
        ok, why = self.risk.allow(ts, self.mid)
        if self.gr.halted(ts):
            ok, why = False, 'global_daily_loss'
        if not ok:
            if any(o.cancel_at is None for o in self.orders):
                self.cancel_all(ts, why)
            if why == 'blackout_T-1h' and p['flatten_at_t1h'] and abs(self.q) > 1e-9:
                self.force_exit(ts, 'T-1h flatten')
            return
        if self.gr.over_cap():
            self.cancel_all(ts, 'global_cap'); self.kills += 1; self.force_exit(ts, 'global_cap')
        self.last_req = ts
        v = self.m['v_cents'] / 100.0
        mid = self.mid
        cap = self.risk.inv_cap(ts)
        fair = mid - p['skew_coeff'] * self.q
        half = p['spread_frac'] * v * self.risk.spread_mult(ts)
        base_size = max(self.m['min_size'], p['clip_shares'] * self.risk.size_mult(ts))
        want = {}
        band = [s for pr, s in self.bids if mid - pr <= v] + [s for pr, s in self.asks if pr - mid <= v]
        sole = p['sole_maker_mode'] == 'reduced' and p['queue_share_cap'] < 1.0 and sum(band) < base_size   # nobody else in the band
        if sole:
            half = p['sole_spread_frac'] * v * self.risk.spread_mult(ts)         # further from mid, smaller: sole-maker regime
            base_size = max(self.m['min_size'], base_size * p['sole_size_frac'])
        for side in ('B', 'S'):
            # inventory handling
            if abs(self.q) > cap:
                if (side == 'B' and self.q > 0) or (side == 'S' and self.q < 0):
                    continue                           # unwind only
            size = base_size
            if self.entry_ts is not None and ts - self.entry_ts > p['pair_window_s']:
                # pair not completed: only exit side, at fair (never average down / re-enter)
                if (side == 'B' and self.q > 0) or (side == 'S' and self.q < 0):
                    continue
                size = min(size, abs(self.q))
            px = fair - half if side == 'B' else fair + half
            px = self._rnd(px)
            # cap resulting position by inventory room
            room = cap - (self.q if side == 'B' else -self.q)
            size = min(size, max(0.0, room)) if room < size else size
            if size < self.m['min_size']:
                continue
            levels = self.bids if side == 'B' else self.asks
            lv = dict(levels)
            best = levels[0][0] if levels else None
            if p['join_not_improve'] and best is not None and abs(best - mid) * 100 <= v * 100 * 0.999:
                if side == 'B' and px > best: px = best
                if side == 'S' and px < best: px = best
            # never average down: don't buy below last buy while holding long etc. (only matters for entries)
            # queue share cap: step back within band until ours/(ours+ahead) <= cap
            t = self._tick(); chosen = None; cur = px
            if sole and abs(px - mid) <= v * 0.97 and 0 < px < 1:
                chosen = px                                  # coherent rule: empty band = sole-maker regime, cap is moot
                cur = None
            for _ in range(200 if cur is not None else 0):
                if abs(cur - mid) > v * 0.97 or cur <= 0.0 or cur >= 1.0:
                    break
                ahead = lv.get(cur, 0.0)
                if size / (size + ahead) <= p['queue_share_cap'] + 1e-12 or p['queue_share_cap'] >= 1.0:
                    chosen = cur; break
                cur = round(cur - t, 4) if side == 'B' else round(cur + t, 4)
            if chosen is None:
                continue
            want[side] = (chosen, size, lv.get(chosen, 0.0))
        thr = p['requote_tick_threshold'] * self._tick()
        for side in ('B', 'S'):
            cur = [o for o in self.orders if o.side == side and o.cancel_at is None and o.rem > 0]
            w = want.get(side)
            if w is None:
                for o in cur: o.cancel_at = ts + self.lat
                continue
            price, size, ahead = w
            if cur and abs(cur[0].price - price) < thr - 1e-12 and cur[0].rem >= size * 0.5:
                continue                               # replace-in-place: keep queue position
            for o in cur: o.cancel_at = ts + self.lat
            self.orders.append(Order(side, price, size, ts, self.lat, self.rng.random() * ahead, size / (size + ahead)))
        self.log.append((ts, 'QUOTE', str({k: v_[:2] for k, v_ in want.items()})))

    def force_exit(self, ts, why):
        """Taker flatten: walk the visible book (pay the spread, honest depth). Used by daily-loss, global cap, T-1h, epoch halt."""
        if abs(self.q) < 1e-9 or not self.book_valid:
            return
        lv = self.bids if self.q > 0 else self.asks
        need = abs(self.q); got = 0.0; cost = 0.0
        for pr, sz in lv:
            t = min(need - got, sz); got += t; cost += t * pr
            if got >= need - 1e-9: break
        if got <= 0: return
        sgn = -1 if self.q > 0 else 1                       # selling when long
        self.q += sgn * got; self.cash -= sgn * cost
        self.fills.append(dict(ts=ts, side='S' if sgn < 0 else 'B', price=cost / got, size=got, trade_price=cost / got, mid=self.mid,
                               adverse=0.0, q_after=self.q, qshare=1.0, taker=True))
        self.gr.update_pos(self.m.get('token', '?'), self.q)
        self.entry_ts = None if abs(self.q) < 1e-9 else self.entry_ts
        self.log.append((ts, 'FORCE_EXIT', '%s size=%.1f unfilled=%.1f' % (why, got, need - got)))

    # ---------------- summary
    def finish(self, settle=None):
        mid = self.mid if self.mid is not None else 0.0
        mark = self.cash + self.q * mid
        d = {}
        d['bound'] = self.bound
        d['fills'] = len(self.fills)
        d['inventory'] = self.q
        d['trading_pnl_mark'] = mark
        d['worst_case_settle_pnl'] = self.cash + min(0.0, self.q) * 1.0 if self.q <= 0 else self.cash
        d['reward_accrued'] = self.acc.total_accrued()
        d['reward_paid_$1floor'] = self.acc.total_paid_if_closed_now()
        d['avg_share_when_sampled'] = self.share_sum / self.samples if self.samples else 0.0
        d['samples'] = self.samples; d['quoted_samples'] = self.quoted_samples; d['gap_minutes'] = self.gap_minutes
        mo = {}
        for _, h, v in self.markouts: mo[h] = mo.get(h, 0.0) + v
        d['markout_sum'] = mo
        d['kills'] = self.kills
        d['risk_log'] = len(self.risk.log)
        d['quoted_frac'] = self.quoted_samples / self.samples if self.samples else 0.0
        d['reward_accrued_split'] = self.acc_split.total_accrued()
        d['reward_range'] = (min(d['reward_accrued'], d['reward_accrued_split']), max(d['reward_accrued'], d['reward_accrued_split']))
        d['pnl_if_yes'] = self.cash + self.q; d['pnl_if_no'] = self.cash; d['pnl_if_5050'] = self.cash + 0.5 * self.q
        if settle is not None: d['pnl_settled'] = self.cash + self.q * settle
        d['verdict_pnl'] = mark                           # THE one PnL definition: trading PnL (spread capture net of adverse selection), rewards EXCLUDED
        d['force_exits'] = sum(1 for _, k, _ in self.log if k == 'FORCE_EXIT')
        d['epoch_halts'] = self.epoch_halts
        d['total_pnl_incl_rewards'] = mark + d['reward_accrued']
        d['total_pnl_incl_paid_rewards'] = mark + d['reward_paid_$1floor']
        return d


def run_events(events, mkt, p, bound, seed=1):
    s = Sim(mkt, p, bound, seed)
    for ev in events:
        s.on_event(ev)
    return s


def run_bounds(events, mkt, p, seed=1):
    ps = run_events(events, mkt, p, 'pess', seed)
    op = run_events(events, mkt, p, 'opt', seed)
    return ps, op
