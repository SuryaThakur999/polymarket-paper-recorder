# polymarket-paper-recorder

A paper-trading rig for Polymarket liquidity rewards. It records public order books and trades for a handful of reward markets, then replays them through a simulated market maker to see whether quoting those markets would make money.

Nothing here can trade. No keys, no wallet, no signed requests, no order code. It only reads public market data. Live trading from Germany is closed to new trades anyway, so paper is the only honest way to test the idea.

## What is in the repo

- `recorder.py`: records the public market WebSocket plus REST snapshots for 9 reward markets into SQLite. Every outage is written to a gaps table, never filled in.
- `run_forever.sh`, `ensure_running.sh`, `health.sh`: restart the recorder if it dies.
- `select_markets.py`, `pick.py`: how the 9 markets were chosen.
- `publish.py`, `status_page.py`, `github_sync.sh`: build a static status page and push the table exports to `data/exports/`.
- `paper-bot/`: the simulator. Paper engine, reward formula, risk layer, A/B test harness, tests. See its README.

## Data

`data/exports/` holds gzip CSVs with a `schema.sql` and a short README for the columns. Order book and trade day files are added once a UTC day is complete. Times are epoch milliseconds, UTC.

## Replay

```
cd paper-bot
python3 -m pytest -q tests
python3 scripts/replay_recorder.py ../data/exports
```

The replay runs the current strategy and three challengers under two fill models, a pessimistic one and an optimistic one, and prints fills and quoted time next to every PnL figure.

## Where this stands

The recorder runs on a sandbox that pauses when nothing is using it, so about a third of wall time is missing. The gaps are flagged, and any rate or uptime figure should skip them. The first archive holds about 12 minutes of data and no paper fills, so there is no profit claim. The simulator will not give a verdict before 14 days of data, 100 paper fills and 20 percent quoted time.

## License

MIT.
