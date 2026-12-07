"""Turn recorded data into engine events. Gaps are returned, never interpolated."""
import json, sqlite3


def events_from_capture(db, token, book_throttle_s=1.0):
    """raw WS messages -> [('book',ts,bids,asks) | ('trade',ts,price,size,taker_side)] for one token."""
    c = sqlite3.connect(db)
    bids, asks = {}, {}
    ev = []; last_emit = -1e18; have_book = False
    for ts, msg in c.execute('select ts,msg from raw order by id'):
        ev.append(('hb', ts))                      # any inbound message (incl. PONG) proves the socket is alive
        try:
            d = json.loads(msg)
        except Exception:
            continue
        for m in (d if isinstance(d, list) else [d]):
            if not isinstance(m, dict): continue
            t = m.get('event_type')
            if t == 'book' and m.get('asset_id') == token:
                bids = {float(x['price']): float(x['size']) for x in m.get('bids', [])}
                asks = {float(x['price']): float(x['size']) for x in m.get('asks', [])}
                have_book = True
                ev.append(('book', ts, sorted(bids.items()), sorted(asks.items()))); last_emit = ts
            elif t == 'price_change' and have_book:
                touched = False
                for ch in m.get('price_changes', []):
                    if ch.get('asset_id') != token: continue
                    side = bids if ch['side'] == 'BUY' else asks
                    sz = float(ch['size']); px = float(ch['price'])
                    if sz == 0: side.pop(px, None)
                    else: side[px] = sz
                    touched = True
                if touched and ts - last_emit >= book_throttle_s:
                    ev.append(('book', ts, sorted(bids.items()), sorted(asks.items()))); last_emit = ts
            elif t == 'last_trade_price' and m.get('asset_id') == token:
                ev.append(('trade', ts, float(m['price']), float(m['size']), m.get('side', 'BUY').upper()))
    return ev


def gaps_from_capture(db):
    c = sqlite3.connect(db)
    return c.execute('select start,end,reason from gaps').fetchall()



import csv, gzip, glob, os
from datetime import datetime
csv.field_size_limit(10 ** 9)


def read_table(src, name):
    """src = recorder sqlite file OR directory of archive exports (<name>.csv.gz / <name>_YYYYMMDD.csv.gz). Rows as dicts of str/None."""
    if os.path.isdir(src):
        rows = []; seen = set()
        for f in sorted(glob.glob(os.path.join(src, name + '.csv.gz')) + glob.glob(os.path.join(src, name + '_[0-9]*.csv.gz'))):
            with gzip.open(f, 'rt', newline='') as fh:
                for r in csv.DictReader(fh):
                    key = r.get('h') or tuple(sorted((k, v) for k, v in r.items() if k != 'id'))   # overlapping exports: dedupe by row hash
                    if key in seen: continue
                    seen.add(key); rows.append(r)
        return rows
    c = sqlite3.connect(src); c.row_factory = sqlite3.Row
    return [dict(r) for r in c.execute(f'select * from {name}')]


def _num(x):
    try: return float(x)
    except Exception: return None


def _book_levels(lv):
    if isinstance(lv, str): lv = json.loads(lv)
    return {float(x['price']): float(x['size']) for x in lv}


def events_from_recorder(src, token, hb_every_s=3.0, book_throttle_s=1.0, rest_trade_dedup_s=5.0, max_silence_s=150.0):
    """Phase-1 recorder (tables raw_events/book_snapshots/trades/gaps) -> engine events for one token.
    Heartbeats: raw_events has no PONGs and quiet books are silent, so liveness = recorder span MINUS recorded gaps (authoritative).
    Everything inside a recorded gap is dropped (books, REST snapshots) and the mirror is reset: flagged, never interpolated."""
    raw = [r for r in read_table(src, 'raw_events')]
    if not raw: return []
    gaps = [(int(g['start_ms']) / 1000.0, (int(g['end_ms']) / 1000.0 if g['end_ms'] not in (None, '') else float('inf'))) for g in read_table(src, 'gaps')]
    in_gap = lambda t: any(a <= t < b for a, b in gaps)
    t_lo = min(int(r['recv_ms']) for r in raw) / 1000.0; t_hi = max(int(r['recv_ms']) for r in raw) / 1000.0
    ev = []
    # Liveness comes from DATA ACTUALLY PRESENT: any recorded message/snapshot (ANY token) vouches for max_silence_s after it.
    # An unrecorded outage (crash, reboot, gap row never written) therefore shows up as missing liveness, not fabricated ticks.
    stamps = [int(r['recv_ms']) / 1000.0 for r in raw] + [int(b['recv_ms']) / 1000.0 for b in read_table(src, 'book_snapshots')]
    stamps.sort(); alive = []
    for t in stamps:
        if alive and t <= alive[-1][1]: alive[-1][1] = t + max_silence_s
        else: alive.append([t, t + max_silence_s])
    for a0, b0 in alive:
        t = a0
        while t <= min(b0, t_hi + max_silence_s):
            if not in_gap(t): ev.append(('hb', t))
            t += hb_every_s
    for gs, ge in gaps:
        if t_lo <= gs <= t_hi + max_silence_s: ev.append(('book_invalid', gs))
    bids, asks = {}, {}; have = False; last_emit = -1e18; gap_idx = 0
    items = [(int(r['recv_ms']) / 1000.0, 'raw', r) for r in raw if r['asset_id'] == token or r['event_type'] == 'price_change']
    for b in read_table(src, 'book_snapshots'):
        if b['asset_id'] == token and b['src'] == 'rest':
            items.append((int(b['recv_ms']) / 1000.0, 'rest', b))
    items.sort(key=lambda x: x[0])
    prev_gapstate = False
    ws_trades = []
    for ts, kind, r in items:
        g = in_gap(ts)
        if g:
            have = False; prev_gapstate = True; continue         # dropped + mirror reset
        if kind == 'rest':
            bids, asks = _book_levels(r['bids']), _book_levels(r['asks']); have = True
            ev.append(('book', ts, sorted(bids.items()), sorted(asks.items()))); last_emit = ts; continue
        m = json.loads(r['payload'])
        et = r['event_type']
        if et == 'book':
            bids, asks = _book_levels(m['bids']), _book_levels(m['asks']); have = True
            ev.append(('book', ts, sorted(bids.items()), sorted(asks.items()))); last_emit = ts
        elif et == 'price_change' and have:
            touched = False
            for ch in m.get('price_changes', []):
                if ch.get('asset_id') != token: continue
                side = bids if ch['side'] == 'BUY' else asks
                px, sz = float(ch['price']), float(ch['size'])
                if sz == 0: side.pop(px, None)
                else: side[px] = sz
                touched = True
            if touched and ts - last_emit >= book_throttle_s:
                ev.append(('book', ts, sorted(bids.items()), sorted(asks.items()))); last_emit = ts
        elif et == 'last_trade_price':
            ev.append(('trade', ts, float(m['price']), float(m['size']), m.get('side', 'BUY').upper()))
            ws_trades.append((ts, float(m['price']), float(m['size'])))
    # REST (data-api) trades: only inside the recorded span, outside gaps, not duplicating a WS trade
    for tr in read_table(src, 'trades'):
        if tr['asset_id'] != token or tr['src'] != 'rest': continue
        ts = int(tr['ts_ms']) / 1000.0
        if ts < t_lo or ts > t_hi or in_gap(ts): continue
        p, sz = float(tr['price']), float(tr['size'])
        if any(abs(ts - a) <= rest_trade_dedup_s and abs(p - b) < 1e-9 and abs(sz - c) < 1e-9 for a, b, c in ws_trades): continue
        ev.append(('trade', ts, p, sz, tr['side'].upper()))
    ev.sort(key=lambda e: e[1])
    return ev


def markets_from_recorder(src):
    out = []
    for m in read_table(src, 'markets'):
        end = datetime.fromisoformat(m['end_date'].replace('Z', '+00:00')).timestamp()
        out.append(dict(token=m['yes_token'], no_token=m['no_token'], condition_id=m['condition_id'], question=m['question'],
                        rate_per_day=float(m['rate_per_day']), v_cents=float(m['max_spread']), min_size=float(m['min_size']),
                        tick=float(m['tick']), end_ts=end, price=float(m['mid_at_pick'] or 0.5)))
    return out
