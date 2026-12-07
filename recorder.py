"""Polymarket PUBLIC read-only recorder. No keys, no wallet, no auth, no order path.
Endpoints used: public market WebSocket, public CLOB /books (GET-style read via POST body of token ids), public data-api /trades."""
import asyncio, json, sqlite3, time, os, sys, signal, hashlib, logging, logging.handlers
import requests, websockets
BASE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE, "data", "pmrec.sqlite"); CKPT = os.path.join(BASE, "state", "checkpoint.json")
WS_URL = "wss://ws-subscriptions-clob.polymarket.com/ws/market"
log = logging.getLogger("rec"); log.setLevel(logging.INFO)
_h = logging.handlers.RotatingFileHandler(os.path.join(BASE, "logs", "recorder.log"), maxBytes=5_000_000, backupCount=10)
_h.setFormatter(logging.Formatter("%(asctime)sZ %(levelname)s %(message)s")); logging.Formatter.converter = time.gmtime
log.addHandler(_h); log.addHandler(logging.StreamHandler(sys.stdout))
SCHEMA = """
PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;
CREATE TABLE IF NOT EXISTS markets(condition_id TEXT PRIMARY KEY, question TEXT, slug TEXT, end_date TEXT, rate_per_day REAL, max_spread REAL, min_size REAL, tick REAL, mid_at_pick REAL, yes_token TEXT, no_token TEXT, picked_at_ms INTEGER, meta TEXT);
CREATE TABLE IF NOT EXISTS sessions(run_id TEXT PRIMARY KEY, start_ms INTEGER, end_ms INTEGER, pid INTEGER, note TEXT);
CREATE TABLE IF NOT EXISTS ws_conns(conn_id TEXT PRIMARY KEY, run_id TEXT, open_ms INTEGER, close_ms INTEGER, last_msg_ms INTEGER, reason TEXT);
CREATE TABLE IF NOT EXISTS raw_events(id INTEGER PRIMARY KEY AUTOINCREMENT, recv_ms INTEGER, conn_id TEXT, event_type TEXT, asset_id TEXT, market TEXT, src_ts_ms INTEGER, payload TEXT, h TEXT);
CREATE INDEX IF NOT EXISTS ix_raw_asset_ts ON raw_events(asset_id, recv_ms);
CREATE TABLE IF NOT EXISTS book_snapshots(id INTEGER PRIMARY KEY AUTOINCREMENT, recv_ms INTEGER, src TEXT, asset_id TEXT, market TEXT, src_ts_ms INTEGER, book_hash TEXT, bids TEXT, asks TEXT, tick TEXT, min_order_size TEXT, h TEXT UNIQUE);
CREATE INDEX IF NOT EXISTS ix_book_asset_ts ON book_snapshots(asset_id, recv_ms);
CREATE TABLE IF NOT EXISTS trades(id INTEGER PRIMARY KEY AUTOINCREMENT, src TEXT, asset_id TEXT, market TEXT, ts_ms INTEGER, price REAL, size REAL, side TEXT, tx_hash TEXT, recv_ms INTEGER, h TEXT UNIQUE);
CREATE INDEX IF NOT EXISTS ix_trades_asset_ts ON trades(asset_id, ts_ms);
CREATE TABLE IF NOT EXISTS gaps(id INTEGER PRIMARY KEY AUTOINCREMENT, start_ms INTEGER, end_ms INTEGER, reason TEXT, run_id TEXT);
CREATE TABLE IF NOT EXISTS gap_minutes(minute_ms INTEGER PRIMARY KEY, reason TEXT);
"""
now_ms = lambda: int(time.time() * 1000)
HASH = lambda *a: hashlib.sha1("|".join(map(str, a)).encode()).hexdigest()
SHIFT = os.environ.get("PMREC_SHIFT", "box")
RUN_ID = SHIFT + "-" + time.strftime("%Y%m%dT%H%M%S", time.gmtime()) + "-%d" % os.getpid()
stats = dict(ws_events=0, books=0, trades_ws=0, trades_rest=0, reconnects=0, last_ws_ms=0, ws_up=False)
stop = asyncio.Event()

def db():
    c = sqlite3.connect(DB, timeout=30, isolation_level=None); c.executescript(SCHEMA); return c
def tryint(x):
    try: return int(float(x))
    except Exception: return None
def write_ckpt(con):
    cnt = {t: con.execute(f"select count(*) from {t}").fetchone()[0] for t in ("raw_events", "book_snapshots", "trades", "gaps", "gap_minutes")}
    d = dict(run_id=RUN_ID, pid=os.getpid(), updated_ms=now_ms(), stats=stats, counts=cnt,
             last_raw_id=con.execute("select coalesce(max(id),0) from raw_events").fetchone()[0])
    tmp = CKPT + ".tmp"; json.dump(d, open(tmp, "w")); os.replace(tmp, CKPT)

def close_open_gap_from_previous(con):
    """On start: previous run's last known alive time (checkpoint) -> now is a flagged gap."""
    try:
        prev = json.load(open(CKPT)); a = prev["updated_ms"]
        # also use last raw event time if later
        r = con.execute("select max(recv_ms) from raw_events").fetchone()[0] or 0
        a = max(a, r)
        con.execute("update sessions set end_ms=? where end_ms is null", (a,))
        con.execute("insert into gaps(start_ms,end_ms,reason,run_id) values(?,?,?,?)", (a, now_ms(), "process_down_between_runs", RUN_ID))
        mark_gap_minutes(con, a, now_ms(), "process_down")
        log.warning("previous run ended ~%d; flagged gap %.1fs", a, (now_ms() - a) / 1000)
    except FileNotFoundError: log.info("no previous checkpoint: fresh start")
def mark_gap_minutes(con, a, b, reason):
    for m in range(a // 60000, b // 60000 + 1):
        con.execute("insert or ignore into gap_minutes values(?,?)", (m * 60000, reason))

def handle_event(con, conn_id, ev, recv):
    et = ev.get("event_type"); asset = ev.get("asset_id"); mk = ev.get("market"); ts = tryint(ev.get("timestamp"))
    if et == "price_change" and ev.get("price_changes"):
        pass
    payload = json.dumps(ev, separators=(",", ":"))
    h = HASH(et, asset, mk, ts, payload)
    cur = con.execute("insert or ignore into raw_events(recv_ms,conn_id,event_type,asset_id,market,src_ts_ms,payload,h) values(?,?,?,?,?,?,?,?)",
                      (recv, conn_id, et, asset, mk, ts, payload, h))
    stats["ws_events"] += 1
    if et == "book":
        con.execute("insert or ignore into book_snapshots(recv_ms,src,asset_id,market,src_ts_ms,book_hash,bids,asks,tick,min_order_size,h) values(?,?,?,?,?,?,?,?,?,?,?)",
                    (recv, "ws", asset, mk, ts, ev.get("hash"), json.dumps(ev.get("bids")), json.dumps(ev.get("asks")), ev.get("tick_size"), ev.get("min_order_size"), HASH("ws", asset, ts, ev.get("hash"))))
        stats["books"] += 1
    elif et == "last_trade_price":
        h2 = HASH("trade", asset, ts, ev.get("price"), ev.get("size"), ev.get("side"), ev.get("transaction_hash"))
        con.execute("insert or ignore into trades(src,asset_id,market,ts_ms,price,size,side,tx_hash,recv_ms,h) values(?,?,?,?,?,?,?,?,?,?)",
                    ("ws", asset, mk, ts, float(ev.get("price") or 0), float(ev.get("size") or 0), ev.get("side"), ev.get("transaction_hash"), recv, h2))
        stats["trades_ws"] += 1

async def ws_loop(con, assets):
    backoff = 1
    while not stop.is_set():
        conn_id = SHIFT[-8:] + "c" + str(now_ms()); opened = None; last = None; reason = "?"
        try:
            async with websockets.connect(WS_URL, ping_interval=None, close_timeout=5, max_size=2**24) as ws:
                await ws.send(json.dumps({"assets_ids": assets, "type": "market"}))
                opened = now_ms(); last = opened; stats["ws_up"] = True; backoff = 1
                con.execute("insert into ws_conns(conn_id,run_id,open_ms) values(?,?,?)", (conn_id, RUN_ID, opened))
                log.info("ws open %s assets=%d", conn_id, len(assets))
                async def pinger():
                    while True:
                        await asyncio.sleep(8); await ws.send("PING")
                pt = asyncio.create_task(pinger())
                try:
                    while not stop.is_set():
                        try: msg = await asyncio.wait_for(ws.recv(), timeout=45)
                        except asyncio.TimeoutError: reason = "silent_45s"; break
                        if os.environ.get("PMREC_TEST_DROP") and now_ms() - opened > int(os.environ["PMREC_TEST_DROP"]) * 1000: await ws.close(code=1011); raise ConnectionError("test drop")
                        recv = now_ms(); last = recv; stats["last_ws_ms"] = recv
                        if msg == "PONG": continue
                        try: data = json.loads(msg)
                        except Exception: log.warning("non-json msg %r", msg[:80]); continue
                        for ev in (data if isinstance(data, list) else [data]):
                            if isinstance(ev, dict): handle_event(con, conn_id, ev, recv)
                    else: reason = "shutdown"
                finally: pt.cancel()
        except Exception as e:
            if reason in ("?", "shutdown"): reason = "error:%s" % type(e).__name__
            else: reason += "+" + type(e).__name__
            log.warning("ws error %r (reason=%s, last_msg_age=%.1fs)", e, reason, (now_ms() - (last or now_ms())) / 1000)
        stats["ws_up"] = False
        closed = now_ms()
        if opened:
            con.execute("update ws_conns set close_ms=?,last_msg_ms=?,reason=? where conn_id=?", (closed, last, reason, conn_id))
        if reason != "shutdown":
            stats["reconnects"] += 1
            a = last or closed
            con.execute("insert into gaps(start_ms,end_ms,reason,run_id) values(?,?,?,?)", (a, closed + backoff * 1000, "ws_" + reason, RUN_ID))
            mark_gap_minutes(con, a, closed + backoff * 1000, "ws_drop")
            log.warning("ws closed (%s); reconnect in %ds", reason, backoff)
            try: await asyncio.wait_for(stop.wait(), timeout=backoff)
            except asyncio.TimeoutError: pass
            backoff = min(backoff * 2, 60)
            await asyncio.get_running_loop().run_in_executor(None, rest_books, con, assets)  # bootstrap snapshot on every (re)connect

def rest_books(_con, assets):
    con = sqlite3.connect(DB, timeout=30, isolation_level=None)
    try:
        r = requests.post("https://clob.polymarket.com/books", json=[{"token_id": a} for a in assets], timeout=20); r.raise_for_status()
        recv = now_ms(); n = 0
        for b in r.json():
            ts = tryint(b.get("timestamp"))
            cur = con.execute("insert or ignore into book_snapshots(recv_ms,src,asset_id,market,src_ts_ms,book_hash,bids,asks,tick,min_order_size,h) values(?,?,?,?,?,?,?,?,?,?,?)",
                (recv, "rest", b.get("asset_id"), b.get("market"), ts, b.get("hash"), json.dumps(b.get("bids")), json.dumps(b.get("asks")), b.get("tick_size"), b.get("min_order_size"), HASH("rest", recv, b.get("asset_id"))))
            n += cur.rowcount
        stats["books"] += n
    except Exception as e: log.warning("rest books failed: %r", e)
    finally: con.close()

def rest_trades(_con, conds, since_s):
    """data-api trades as cross-check/backfill; deduped by unique hash."""
    con = sqlite3.connect(DB, timeout=30, isolation_level=None)
    n = 0
    for c in conds:
        try:
            r = requests.get("https://data-api.polymarket.com/v2/trades", params={"condition": c, "limit": 200}, timeout=20)
            if r.status_code != 200: continue
            for t in r.json().get("data", []):
                ts = int(t["timestamp"]) * 1000
                if ts < since_s * 1000: continue
                h = HASH("rest", t.get("transaction_hash"), t.get("token_id"), t.get("price"), t.get("size"), t.get("side"), t.get("timestamp"))
                n += con.execute("insert or ignore into trades(src,asset_id,market,ts_ms,price,size,side,tx_hash,recv_ms,h) values(?,?,?,?,?,?,?,?,?,?)",
                    ("rest", t.get("token_id"), c, ts, float(t["price"]), float(t["size"]), t.get("side"), t.get("transaction_hash"), now_ms(), h)).rowcount
        except Exception as e: log.warning("rest trades %s: %r", c[:10], e)
    con.close(); stats["trades_rest"] += n

async def lagmon():
    while not stop.is_set():
        t = time.monotonic(); await asyncio.sleep(1)
        lag = time.monotonic() - t - 1
        if lag > 3: log.warning("EVENT LOOP STALL %.1fs", lag)

async def periodic(con, assets, conds):
    last_trades = int(time.time()) - 3600
    tick = 0
    while not stop.is_set():
        try: await asyncio.wait_for(stop.wait(), timeout=10)
        except asyncio.TimeoutError: pass
        tick += 1
        write_ckpt(con)
        if tick % 6 == 0: await asyncio.get_running_loop().run_in_executor(None, rest_books, con, assets)  # every 60s
        if tick % 30 == 0:
            t0 = last_trades; last_trades = int(time.time()) - 600
            await asyncio.get_running_loop().run_in_executor(None, rest_trades, con, conds, t0)
        if tick % 6 == 0:
            log.info("hb ws_up=%s events=%d books=%d trades_ws=%d rest=%d reconnects=%d", stats["ws_up"], stats["ws_events"], stats["books"], stats["trades_ws"], stats["trades_rest"], stats["reconnects"])

async def main():
    con = db()
    mk = json.load(open(os.path.join(BASE, "state", "markets.json")))
    for m in mk:
        con.execute("insert or ignore into markets values(?,?,?,?,?,?,?,?,?,?,?,?,?)", (m["condition_id"], m["question"], m["slug"], m["end"], m["rate_per_day"], m["max_spread"], m["min_size"], m["tick"], m["mid"], m["tokens"][0], m["tokens"][1], now_ms(), json.dumps(m)))
    assets = [t for m in mk for t in m["tokens"]]; conds = [m["condition_id"] for m in mk]
    close_open_gap_from_previous(con)
    con.execute("insert into sessions values(?,?,?,?,?)", (RUN_ID, now_ms(), None, os.getpid(), "start"))
    loop = asyncio.get_running_loop()
    for s in (signal.SIGTERM, signal.SIGINT): loop.add_signal_handler(s, stop.set)
    await loop.run_in_executor(None, rest_books, con, assets)
    await loop.run_in_executor(None, rest_trades, con, conds, int(time.time()) - 3600)
    write_ckpt(con)
    await asyncio.gather(ws_loop(con, assets), periodic(con, assets, conds), lagmon())
    con.execute("update sessions set end_ms=?,note='clean_stop' where run_id=?", (now_ms(), RUN_ID)); write_ckpt(con); log.info("clean stop")
if __name__ == "__main__": asyncio.run(main())
