-- SQLite schema of pmrec.sqlite. CSV exports use these column names in this order. Timestamps are epoch milliseconds UTC.
CREATE TABLE book_snapshots(id INTEGER PRIMARY KEY AUTOINCREMENT, recv_ms INTEGER, src TEXT, asset_id TEXT, market TEXT, src_ts_ms INTEGER, book_hash TEXT, bids TEXT, asks TEXT, tick TEXT, min_order_size TEXT, h TEXT UNIQUE);
CREATE TABLE gap_minutes(minute_ms INTEGER PRIMARY KEY, reason TEXT);
CREATE TABLE gaps(id INTEGER PRIMARY KEY AUTOINCREMENT, start_ms INTEGER, end_ms INTEGER, reason TEXT, run_id TEXT);
CREATE TABLE markets(condition_id TEXT PRIMARY KEY, question TEXT, slug TEXT, end_date TEXT, rate_per_day REAL, max_spread REAL, min_size REAL, tick REAL, mid_at_pick REAL, yes_token TEXT, no_token TEXT, picked_at_ms INTEGER, meta TEXT);
CREATE TABLE raw_events(id INTEGER PRIMARY KEY AUTOINCREMENT, recv_ms INTEGER, conn_id TEXT, event_type TEXT, asset_id TEXT, market TEXT, src_ts_ms INTEGER, payload TEXT, h TEXT);
CREATE TABLE sessions(run_id TEXT PRIMARY KEY, start_ms INTEGER, end_ms INTEGER, pid INTEGER, note TEXT);
CREATE TABLE trades(id INTEGER PRIMARY KEY AUTOINCREMENT, src TEXT, asset_id TEXT, market TEXT, ts_ms INTEGER, price REAL, size REAL, side TEXT, tx_hash TEXT, recv_ms INTEGER, h TEXT UNIQUE);
CREATE TABLE ws_conns(conn_id TEXT PRIMARY KEY, run_id TEXT, open_ms INTEGER, close_ms INTEGER, last_msg_ms INTEGER, reason TEXT);
CREATE INDEX ix_book_asset_ts ON book_snapshots(asset_id, recv_ms);
CREATE INDEX ix_raw_asset_ts ON raw_events(asset_id, recv_ms);
CREATE INDEX ix_trades_asset_ts ON trades(asset_id, ts_ms);
