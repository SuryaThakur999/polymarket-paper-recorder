Polymarket paper recorder archive (public market data only: no keys, no wallet, no orders).
Times: all *_ms columns are epoch milliseconds UTC. CSV files are gzip, first row is the header, columns match schema.sql.

schema.sql                   CREATE TABLE/INDEX statements for every table (SQLite).
source.tar.gz                recorder, publisher, market selection code, state/markets.json, candidates.json.
raw_events_YYYYMMDD.csv.gz   every WebSocket message, one row each, by recv_ms UTC day. payload = original JSON. Event types seen so far: book, price_change, last_trade_price (others may appear). asset_id is empty for price_change (asset ids are inside payload.price_changes).
book_snapshots_YYYYMMDD.csv.gz  full order book snapshots (bids/asks as JSON lists of {price,size}); src=ws (on subscribe or book event) or rest (every 60s poll, also at every reconnect). By recv_ms day.
trades_YYYYMMDD.csv.gz       trades by ts_ms day. src=ws (last_trade_price) or rest (data-api v2 cross-check); the same trade can appear once per src, dedupe on tx_hash+asset_id+price+size if you need one copy.
markets.csv.gz               the recorded markets: condition_id, question, reward rate/day, max spread, min size, tick, yes_token, no_token, meta JSON.
sessions.csv.gz              each recorder process start (run_id, start_ms, end_ms).
ws_conns.csv.gz              each WebSocket connection: open/close/last message times and close reason.
gaps.csv.gz                  flagged outages (start_ms, end_ms, reason). Data inside a gap is MISSING, never interpolated.
gap_minutes.csv.gz           every whole UTC minute (minute_ms) touched by a gap. Exclude these minutes from any rate/uptime calculation.
Today's (UTC) day files are rewritten every ~20 min; earlier days are final. Gaps and sessions tables are full copies each cycle.
