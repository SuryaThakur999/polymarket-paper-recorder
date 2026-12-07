"""Public market-channel capture (read-only). wss://ws-subscriptions-clob.polymarket.com/ws/market, no auth.
Raw messages stored with receive timestamps in SQLite WAL; auto-reconnect+resubscribe; gaps logged, never interpolated.
Resume-safe: append-only, restart just opens a new session row."""
import asyncio, json, sqlite3, time, os, sys, signal
import requests

WS = 'wss://ws-subscriptions-clob.polymarket.com/ws/market'
SCHEMA = """CREATE TABLE IF NOT EXISTS raw(id INTEGER PRIMARY KEY, ts REAL, session INT, msg TEXT);
CREATE TABLE IF NOT EXISTS sessions(id INTEGER PRIMARY KEY, start REAL, end REAL);
CREATE TABLE IF NOT EXISTS gaps(start REAL, end REAL, reason TEXT);
CREATE TABLE IF NOT EXISTS markets(token TEXT PRIMARY KEY, meta TEXT);"""


def select_markets(n=6, min_rate=20, days=(60, 400), exclude=('bitcoin', 'btc', 'ethereum', 'eth ', 'solana', 'xrp', 'up or down',
                   'price', 'tweet', 'fed ', 'earnings', 'nba', 'nfl', 'nhl', 'mlb', 'vs.')):
    r = requests.get('https://clob.polymarket.com/rewards/markets/current', timeout=30).json()['data']
    r = [x for x in r if x.get('rewards_config') and x['rewards_config'][0].get('rate_per_day', 0) >= min_rate]
    r.sort(key=lambda x: -x['rewards_config'][0]['rate_per_day'])
    out = []
    now = time.time()
    for x in r[:300]:
        try:
            m = requests.get('https://clob.polymarket.com/markets/' + x['condition_id'], timeout=20).json()
        except Exception:
            continue
        q = (m.get('question') or '').lower()
        if any(e in q for e in exclude) or not m.get('accepting_orders'):
            continue
        end = m.get('end_date_iso')
        try:
            from datetime import datetime
            e = datetime.fromisoformat(end.replace('Z', '+00:00')).timestamp()
        except Exception:
            continue
        d = (e - now) / 86400
        if not (days[0] <= d <= days[1]):
            continue
        tok = m['tokens'][0]
        if not (0.15 <= tok.get('price', 0) <= 0.85):
            continue
        out.append(dict(token=tok['token_id'], condition_id=x['condition_id'], question=m['question'], rate_per_day=x['rewards_config'][0]['rate_per_day'],
                        v_cents=x['rewards_max_spread'], min_size=x['rewards_min_size'], tick=m.get('minimum_tick_size', 0.01), end_ts=e, price=tok['price']))
        if len(out) >= n:
            break
    return out


async def run(db, tokens, seconds=None):
    import websockets
    c = sqlite3.connect(db); c.execute('PRAGMA journal_mode=WAL'); c.executescript(SCHEMA)
    sid = c.execute('INSERT INTO sessions(start) VALUES(?)', (time.time(),)).lastrowid; c.commit()
    t_end = time.time() + seconds if seconds else None
    stop = False
    def _stop(*a):
        nonlocal stop; stop = True
    signal.signal(signal.SIGTERM, _stop); signal.signal(signal.SIGINT, _stop)
    last_msg = time.time(); n = 0
    while not stop and (t_end is None or time.time() < t_end):
        try:
            async with websockets.connect(WS, ping_interval=10, ping_timeout=10) as ws:
                await ws.send(json.dumps({'assets_ids': tokens, 'type': 'market'}))
                if time.time() - last_msg > 5 and n:
                    c.execute('INSERT INTO gaps VALUES(?,?,?)', (last_msg, time.time(), 'ws_reconnect')); c.commit()
                lp = 0.0
                while not stop and (t_end is None or time.time() < t_end):
                    if time.time() - lp > 5:
                        await ws.send('PING'); lp = time.time()      # app-level heartbeat so quiet books are not mistaken for a dead socket
                    try:
                        m = await asyncio.wait_for(ws.recv(), timeout=4)
                    except asyncio.TimeoutError:
                        continue
                    
                    last_msg = time.time(); n += 1
                    c.execute('INSERT INTO raw(ts,session,msg) VALUES(?,?,?)', (last_msg, sid, m))
                    if n % 50 == 0: c.commit()
        except Exception as e:
            c.execute('INSERT INTO gaps VALUES(?,?,?)', (last_msg, time.time(), 'err:' + repr(e)[:100])); c.commit()
            await asyncio.sleep(2)
    c.execute('UPDATE sessions SET end=? WHERE id=?', (time.time(), sid)); c.commit()
    return n


if __name__ == '__main__':
    db = sys.argv[1]; secs = int(sys.argv[2]) if len(sys.argv) > 2 else None
    c = sqlite3.connect(db); c.executescript(SCHEMA)
    rows = c.execute('select token,meta from markets').fetchall()
    if not rows:
        ms = select_markets()
        for m in ms: c.execute('INSERT OR REPLACE INTO markets VALUES(?,?)', (m['token'], json.dumps(m)))
        c.commit(); rows = [(m['token'], '') for m in ms]
    print('markets', [json.loads(r[1])['question'] if r[1] else r[0] for r in rows], flush=True)
    print('msgs', asyncio.run(run(db, [r[0] for r in rows], secs)), flush=True)
