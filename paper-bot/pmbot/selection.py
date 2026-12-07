"""Market selection v2 (quiet, uncrowded, no taker delay / game start, low volatility). Public REST only.
Ranks by reward rate per $ of COMPETING in-band depth (a crowded top-rate pool is the opposite of the quiet-market thesis)."""
import time, statistics, requests
from datetime import datetime

EXCLUDE = ('bitcoin', 'btc', 'ethereum', 'eth ', 'solana', 'xrp', 'up or down', 'price', 'tweet', 'fed ', 'earnings', 'nba', 'nfl', 'nhl', 'mlb', 'vs.')
G = 'https://clob.polymarket.com'


def refresh_rewards(condition_id):
    """Fresh rewards config for one market (call at every session start; configs change)."""
    d = requests.get(f'{G}/rewards/markets/{condition_id}', timeout=20).json().get('data') or []
    if not d or not d[0].get('rewards_config'): return None
    x = d[0]
    return dict(rate_per_day=sum(c.get('rate_per_day', 0) for c in x['rewards_config']), v_cents=x.get('rewards_max_spread'), min_size=x.get('rewards_min_size'))


def band_depth_usd(token, v_cents):
    b = requests.get(f'{G}/book', params={'token_id': token}, timeout=20).json()
    bids = [(float(x['price']), float(x['size'])) for x in b.get('bids', [])]; asks = [(float(x['price']), float(x['size'])) for x in b.get('asks', [])]
    if not bids or not asks: return None, None
    mid = (max(p for p, _ in bids) + min(p for p, _ in asks)) / 2
    v = v_cents / 100
    return mid, sum(p * s for p, s in bids if mid - p <= v) + sum(p * s for p, s in asks if p - mid <= v)


def volatility(token):
    h = requests.get(f'{G}/prices-history', params={'market': token, 'interval': '1w', 'fidelity': 60}, timeout=20).json().get('history', [])
    ps = [x['p'] for x in h]
    if len(ps) < 24: return None
    d = [abs(b - a) for a, b in zip(ps, ps[1:])]
    last24 = ps[-24:]
    return dict(max_step=max(d), sd_step=statistics.pstdev([b - a for a, b in zip(ps, ps[1:])]), range24=max(last24) - min(last24))


def select(n=8, scan=80, days=(60, 400), min_rate=20, max_range24=0.08, max_sd=0.02):
    r = requests.get(f'{G}/rewards/markets/current', timeout=30).json()['data']
    r = [x for x in r if x.get('rewards_config') and x['rewards_config'][0].get('rate_per_day', 0) >= min_rate]
    r.sort(key=lambda x: -x['rewards_config'][0]['rate_per_day']); out = []; now = time.time(); why = {}
    for x in r[:scan]:
        m = requests.get(f"{G}/markets/{x['condition_id']}", timeout=20).json()
        q = (m.get('question') or '').lower()
        def no(reason): why[reason] = why.get(reason, 0) + 1
        if any(e in q for e in EXCLUDE) or not m.get('accepting_orders'): no('category/closed'); continue
        if m.get('seconds_delay'): no('taker_delay'); continue
        if m.get('game_start_time'): no('game_start'); continue
        try: e = datetime.fromisoformat(m['end_date_iso'].replace('Z', '+00:00')).timestamp()
        except Exception: no('no_end'); continue
        if not days[0] <= (e - now) / 86400 <= days[1]: no('horizon'); continue
        tok = m['tokens'][0]['token_id']; v = x['rewards_max_spread']
        mid, depth = band_depth_usd(tok, v)
        if mid is None or not 0.15 <= mid <= 0.85: no('mid'); continue
        vol = volatility(tok)
        if vol is None or vol['range24'] > max_range24 or vol['sd_step'] > max_sd: no('volatile/no_history'); continue
        rate = x['rewards_config'][0]['rate_per_day']
        out.append(dict(token=tok, condition_id=x['condition_id'], question=m['question'], rate_per_day=rate, v_cents=v, min_size=x['rewards_min_size'],
                        tick=m.get('minimum_tick_size', 0.01), end_ts=e, price=mid, band_depth_usd=depth, score=rate / (1 + depth), vol=vol))
    out.sort(key=lambda d: -d['score'])
    return out[:n], why
