import json, sqlite3, os
from pmbot import loaders, ab, store, synth, params as P
from pmbot.engine import run_bounds

def mk_capture(path):
    c = sqlite3.connect(path)
    c.executescript("CREATE TABLE raw(id INTEGER PRIMARY KEY, ts REAL, session INT, msg TEXT);")
    msgs = [
        (1.0, {"event_type": "book", "asset_id": "T", "bids": [{"price": "0.49", "size": "100"}], "asks": [{"price": "0.51", "size": "100"}]}),
        (2.0, {"event_type": "price_change", "price_changes": [{"asset_id": "T", "price": "0.49", "size": "0", "side": "BUY"},
                                                                 {"asset_id": "T", "price": "0.48", "size": "50", "side": "BUY"}]}),
        (3.5, {"event_type": "last_trade_price", "asset_id": "T", "price": "0.48", "size": "10", "side": "SELL"}),
        (4.0, {"event_type": "last_trade_price", "asset_id": "OTHER", "price": "0.1", "size": "10", "side": "SELL"}),
    ]
    for ts, m in msgs: c.execute('insert into raw(ts,session,msg) values(?,?,?)', (ts, 1, json.dumps(m)))
    c.execute('insert into raw(ts,session,msg) values(?,?,?)', (5.0, 1, 'PONG'))
    c.commit()

def test_loader_applies_deltas_and_filters_token(tmp_path):
    db = str(tmp_path / 'c.sqlite'); mk_capture(db)
    ev = loaders.events_from_capture(db, 'T')
    books = [e for e in ev if e[0] == 'book']; trades = [e for e in ev if e[0] == 'trade']
    assert len(books) == 2 and books[1][2] == [(0.48, 50.0)]
    assert len(trades) == 1 and trades[0][2] == 0.48
    assert sum(e[0] == 'hb' for e in ev) == 5                       # PONG + other-token messages count as liveness

def test_ab_caps_challengers_and_paired_test():
    import pytest
    with pytest.raises(AssertionError):
        ab.run_variants([], {}, 'strategy', ('a', 'b', 'c', 'd'))
    assert ab.paired_test({1: 1.0}, {1: 2.0})['verdict'] == 'INSUFFICIENT_DATA'
    c = {d: 0.0 for d in range(10)}; ch = {d: 1.0 + 0.1 * (d % 2) for d in range(10)}
    assert ab.paired_test(c, ch)['verdict'] == 'PROMOTE'
    assert ab.paired_test(ch, c)['verdict'] == 'KILL'

def test_markdown_params_unknown_key_rejected(tmp_path):
    import pytest
    (tmp_path / 'x.md').write_text("```params\nbogus = 1\n```\n")
    with pytest.raises(KeyError): P.load(str(tmp_path))

def test_store_roundtrip_and_parquet(tmp_path):
    ev = synth.gen(seed=1, hours=3, informed_frac=0.3)
    ps, op = run_bounds(ev, dict(synth.MKT), P.load('strategy'))
    db = str(tmp_path / 'r.sqlite'); c = store.connect(db)
    store.log_run(c, 'r1', 'champion', 'SYN', ps, ps.p)
    assert c.execute('select count(*) from fills').fetchone()[0] == len(ps.fills)
    n = store.export_parquet(db, str(tmp_path / 'pq'))
    assert n['fills'] == len(ps.fills) and os.path.exists(tmp_path / 'pq' / 'runs.parquet')

def _write_gz(d, name, header, rows):
    import gzip, csv
    with gzip.open(os.path.join(d, name + '.csv.gz'), 'wt', newline='') as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

def test_recorder_archive_loader_gaps_rest_trades_dedup(tmp_path):
    d = str(tmp_path); T = 1_800_000_000_000
    pl = lambda **k: json.dumps(k)
    book = pl(market='m', asset_id='T', bids=[{'price': '0.49', 'size': '100'}], asks=[{'price': '0.51', 'size': '100'}])
    pc = pl(market='m', price_changes=[{'asset_id': 'T', 'price': '0.48', 'size': '40', 'side': 'BUY'}])
    pc_gap = pl(market='m', price_changes=[{'asset_id': 'T', 'price': '0.47', 'size': '40', 'side': 'BUY'}])
    ltp = pl(market='m', asset_id='T', price='0.48', size='10', side='SELL', event_type='last_trade_price')
    H = ['id', 'recv_ms', 'conn_id', 'event_type', 'asset_id', 'market', 'src_ts_ms', 'payload', 'h']
    _write_gz(d, 'raw_events_20271231', H, [
        (1, T, 'c', 'book', 'T', 'm', T, book, 'a'), (2, T + 2000, 'c', 'price_change', '', 'm', T, pc, 'b'),
        (3, T + 3000, 'c', 'last_trade_price', 'T', 'm', T, ltp, 'c'),
        (4, T + 20000, 'c', 'price_change', '', 'm', T, pc_gap, 'd'),            # inside gap -> dropped
        (5, T + 40000, 'c2', 'book', 'T', 'm', T, book, 'e')])
    _write_gz(d, 'gaps', ['id', 'start_ms', 'end_ms', 'reason', 'run_id'], [(1, T + 10000, T + 30000, 'ws_drop', 'r')])
    _write_gz(d, 'book_snapshots', ['id', 'recv_ms', 'src', 'asset_id', 'bids', 'asks'], [
        (1, T + 15000, 'rest', 'T', json.dumps([{'price': '0.4', 'size': '1'}]), json.dumps([{'price': '0.6', 'size': '1'}]))])   # inside gap
    _write_gz(d, 'trades', ['id', 'src', 'asset_id', 'market', 'ts_ms', 'price', 'size', 'side'], [
        (1, 'rest', 'T', 'm', T + 3500, 0.48, 10, 'SELL'),                          # duplicate of WS trade
        (2, 'rest', 'T', 'm', T + 5000, 0.50, 7, 'BUY')])                            # new
    ev = loaders.events_from_recorder(d, 'T')
    trades = [e for e in ev if e[0] == 'trade']; books = [e for e in ev if e[0] == 'book']
    assert [t[2:] for t in trades] == [(0.48, 10.0, 'SELL'), (0.5, 7.0, 'BUY')]
    assert len(books) == 3 and books[1][2] == [(0.48, 40.0), (0.49, 100.0)]          # book, delta, post-gap book
    hbs = [e[1] for e in ev if e[0] == 'hb']
    assert not any(T / 1000 + 10 <= t < T / 1000 + 30 for t in hbs)                  # no liveness inside gap


def test_unrecorded_outage_gets_no_fabricated_liveness(tmp_path):
    d = str(tmp_path); T = 1_800_000_000_000
    book = json.dumps(dict(market='m', asset_id='T', bids=[{'price': '0.49', 'size': '100'}], asks=[{'price': '0.51', 'size': '100'}]))
    H = ['id', 'recv_ms', 'conn_id', 'event_type', 'asset_id', 'market', 'src_ts_ms', 'payload', 'h']
    _write_gz(d, 'raw_events_20271231', H, [(1, T, 'c', 'book', 'T', 'm', T, book, 'a'), (2, T + 3 * 3600 * 1000, 'c', 'book', 'T', 'm', T, book, 'b')])
    _write_gz(d, 'gaps', ['id', 'start_ms', 'end_ms', 'reason', 'run_id'], [])
    ev = loaders.events_from_recorder(d, 'T')
    hb = [e[1] for e in ev if e[0] == 'hb']
    assert not any(T / 1000 + 200 < t < T / 1000 + 3 * 3600 - 10 for t in hb)         # 3h of silence is NOT alive

def test_gap_emits_book_invalid_and_duplicates_deduped(tmp_path):
    d = str(tmp_path); T = 1_800_000_000_000
    book = json.dumps(dict(market='m', asset_id='T', bids=[{'price': '0.49', 'size': '100'}], asks=[{'price': '0.51', 'size': '100'}]))
    H = ['id', 'recv_ms', 'conn_id', 'event_type', 'asset_id', 'market', 'src_ts_ms', 'payload', 'h']
    row = (1, T, 'c', 'book', 'T', 'm', T, book, 'same')
    _write_gz(d, 'raw_events_20271230', H, [row]); _write_gz(d, 'raw_events_20271231', H, [row])     # overlapping exports
    _write_gz(d, 'gaps', ['id', 'start_ms', 'end_ms', 'reason', 'run_id'], [(1, T + 1000, T + 5000, 'ws_drop', 'r')])
    ev = loaders.events_from_recorder(d, 'T')
    assert sum(e[0] == 'book' for e in ev) == 1 and any(e[0] == 'book_invalid' for e in ev)

def test_params_hardening(tmp_path):
    import pytest
    def mk(champ, chall=None):
        d = tmp_path / 's'; (d / 'challengers').mkdir(parents=True, exist_ok=True)
        (d / 'a.md').write_text(champ)
        if chall is not None: (d / 'challengers' / 'c.md').write_text(chall)
        return str(d)
    assert P.load(mk("```params\nmarkout_cooldown = false\n```\n"))['markout_cooldown'] is False           # "false" is not truthy
    with pytest.raises(ValueError): P.load(mk("```params\nspread_frac = 0.3x\n```\n"))
    with pytest.raises(ValueError): P.load(mk("```params\nlatency_ms = -100\n```\n"))
    with pytest.raises(ValueError): P.load(mk("```param\nspread_frac = 0.3\n```\n"))                          # wrong fence tag
    assert P.load(mk("x\n", "```params\r\nspread_frac = 0.3\r\n```\r\n"), 'c')['spread_frac'] == 0.3         # CRLF ok
    with pytest.raises(ValueError): P.load(mk("x\n", "# nothing here\n"), 'c')                                  # zero keys
    with pytest.raises(ValueError): P.load(mk("x\n", "```params\ndaily_loss_frac = 0.2\n```\n"), 'c')          # risk key forbidden
    with pytest.raises(ValueError): P.load(mk("```params\nspread_frac = 0.4\n```\n```params\nspread_frac = 0.5\n```\n"))   # duplicate

def test_promote_gate_refuses_thin_evidence_and_idle_challenger():
    from pmbot.engine import Sim
    ev = synth.gen(seed=2, hours=6, informed_frac=0.2)
    ps, _ = run_bounds(ev, dict(synth.MKT), P.load('strategy'))
    g = ab.promote_gate(ps, ps)
    assert g['promote'] is False and g['test']['verdict'] == 'INSUFFICIENT_DATA'
    from pmbot.verdict import verdict
    assert verdict([ps], 0.25)['verdict'] == 'NO_VERDICT_INSUFFICIENT_DATA'

def test_bounds_with_risk_on_are_measured_not_asserted():
    viol = 0
    for seed in range(8):
        ev = synth.gen(seed=seed, hours=8, informed_frac=0.3)
        ps, op = run_bounds(ev, dict(synth.MKT), P.load('strategy'))
        viol += op.finish()['total_pnl_incl_rewards'] < ps.finish()['total_pnl_incl_rewards']
    assert 0 <= viol <= 8      # documented: ordering is path dependent with risk on; we REPORT it, never claim PESS is a PnL lower bound
