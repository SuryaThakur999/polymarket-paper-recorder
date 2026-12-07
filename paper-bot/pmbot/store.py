"""SQLite live log (WAL) + DuckDB/Parquet analysis export."""
import sqlite3, os, json

SCHEMA = """
CREATE TABLE IF NOT EXISTS runs(run_id TEXT PRIMARY KEY, variant TEXT, bound TEXT, market TEXT, git_rev TEXT, params TEXT, started REAL, summary TEXT);
CREATE TABLE IF NOT EXISTS fills(run_id TEXT, ts REAL, side TEXT, price REAL, size REAL, trade_price REAL, mid REAL, adverse REAL, q_after REAL, qshare REAL, taker INT);
CREATE TABLE IF NOT EXISTS markouts(run_id TEXT, fill_idx INT, horizon_s INT, value REAL);
CREATE TABLE IF NOT EXISTS epochs(run_id TEXT, day INT, accrued REAL, paid REAL);
CREATE TABLE IF NOT EXISTS events_log(run_id TEXT, ts REAL, kind TEXT, detail TEXT);
CREATE INDEX IF NOT EXISTS ix_f ON fills(run_id); CREATE INDEX IF NOT EXISTS ix_e ON events_log(run_id);
"""


def connect(path):
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    c = sqlite3.connect(path)
    c.execute('PRAGMA journal_mode=WAL'); c.executescript(SCHEMA)
    return c


def log_run(c, run_id, variant, market, sim, params, git_rev='', started=0.0):
    summ = sim.finish()
    c.execute('INSERT OR REPLACE INTO runs VALUES(?,?,?,?,?,?,?,?)',
              (run_id, variant, sim.bound, market, git_rev, json.dumps(params, default=str), started, json.dumps(summ, default=str)))
    c.execute('DELETE FROM fills WHERE run_id=?', (run_id,)); c.execute('DELETE FROM markouts WHERE run_id=?', (run_id,))
    c.execute('DELETE FROM epochs WHERE run_id=?', (run_id,)); c.execute('DELETE FROM events_log WHERE run_id=?', (run_id,))
    c.executemany('INSERT INTO fills VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                  [(run_id, f['ts'], f['side'], f['price'], f['size'], f['trade_price'], f['mid'], f['adverse'], f['q_after'], f.get('qshare', 1.0), int(f.get('taker', False))) for f in sim.fills])
    c.executemany('INSERT INTO markouts VALUES(?,?,?,?)', [(run_id, i, h, v) for i, h, v in sim.markouts])
    hist = list(sim.acc.history) + ([(sim.acc.day, sim.acc.accrued_today, sim.acc.accrued_today if sim.acc.accrued_today >= 1 else 0.0)] if sim.acc.day is not None else [])
    c.executemany('INSERT INTO epochs VALUES(?,?,?,?)', [(run_id, d, a, pd) for d, a, pd in hist])
    c.executemany('INSERT INTO events_log VALUES(?,?,?,?)',
                  [(run_id, ts, k, d) for ts, k, d in sim.risk.log] + [(run_id, ts, k, d) for ts, k, d in sim.log if k != 'QUOTE'])
    c.commit()


def export_parquet(sqlite_path, outdir):
    import duckdb
    os.makedirs(outdir, exist_ok=True)
    d = duckdb.connect(); d.execute("INSTALL sqlite; LOAD sqlite;") if False else None
    import sqlite3 as s3, pandas as pd
    c = s3.connect(sqlite_path)
    n = {}
    for t in ('runs', 'fills', 'markouts', 'epochs', 'events_log'):
        df = pd.read_sql(f'select * from {t}', c)
        d.register('df', df)
        d.execute(f"COPY (SELECT * FROM df) TO '{outdir}/{t}.parquet' (FORMAT PARQUET)")
        n[t] = len(df)
    return n
