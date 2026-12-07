<p align="center">
  <img src="assets/readme-banner.png" alt="Cumulative order book depth for a recorded Polymarket market, with the project name above it" width="100%" />
</p>

<h1 align="center">polymarket-paper-recorder</h1>
<p align="center"><em>record the order books, replay a market maker, read the honest numbers.</em></p>

<p align="center">
  Records public Polymarket order books and trades for nine reward markets, then replays them through a simulated
  market maker to test whether quoting those markets would pay. Paper only. No keys, no wallet, no orders.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/license-MIT-3776AB?style=flat" alt="MIT license">
  <img src="https://img.shields.io/badge/cost-%240-0ea47a?style=flat" alt="Runs for free">
  <img src="https://img.shields.io/badge/no%20API%20keys-%E2%9C%93-5b5bd6?style=flat" alt="No API keys required">
  <img src="https://img.shields.io/badge/trading-paper%20only-lightgrey?style=flat" alt="Paper only">
</p>

<p align="center"><sub><a href="#why">Why</a> · <a href="#whats-in-the-box">What's in the box</a> · <a href="#data">Data</a> · <a href="#quick-start">Quick start</a> · <a href="#where-this-stands">Where this stands</a> · <a href="#license">License</a></sub></p>

---

## Why

Polymarket pays liquidity rewards to people who keep two-sided quotes near the midpoint. Whether that pays after you get picked off by informed traders is the open question, and the only way to answer it without risking money is to record the real books and simulate.

Two honest things up front:

- **It costs $0 to run.** Public endpoints only. No API keys, no wallet, no signed requests, and no code path that places an order. Live trading from Germany is closed to new trades anyway, so paper is the only honest test.
- **There is no result yet.** The first archive holds about 12 minutes of data and zero paper fills. The simulator refuses to give a verdict before 14 days of data, 100 paper fills and 20 percent quoted time.

## What's in the box

| Path | What it is |
|---|---|
| `recorder.py` | Records the public market WebSocket plus REST snapshots for 9 reward markets into SQLite. Every outage goes into a gaps table and is never filled in. |
| `run_forever.sh`, `ensure_running.sh`, `health.sh` | Restart the recorder if it dies. |
| `select_markets.py`, `pick.py` | How the 9 markets were chosen: quiet, long-dated, no crypto ladders. |
| `publish.py`, `status_page.py`, `github_sync.sh` | Build a static status page and push the table exports to `data/exports/`. |
| `paper-bot/` | The simulator: paper engine, reward formula, risk layer, A/B harness, tests. See its README. |

## Data

`data/exports/` holds gzip CSVs, a `schema.sql` and a short README that explains every column. Order book and trade day files are added once a UTC day is complete. Times are epoch milliseconds, UTC. Skip the minutes listed in `gap_minutes` when you compute any rate or uptime.

## Quick start

```bash
cd paper-bot
python3 -m pytest -q tests
python3 scripts/replay_recorder.py ../data/exports
```

The replay runs the current strategy and three challengers under a pessimistic and an optimistic fill model. Every PnL figure prints next to its fill count and the share of time it was quoting, so a profit can never hide an idle bot.

## Live recording

Recording runs on GitHub Actions, free, no keys: [record.yml](.github/workflows/record.yml). A new shift starts every 5 hours and records for 5h45m, so two recorders overlap at every hand-off and no minute goes uncovered. Each shift pushes its new rows every 15 minutes to the [`data` branch](../../tree/data) as gzip CSV. Current numbers: [STATUS.md](../../blob/data/STATUS.md). Runs: [Actions](../../actions/workflows/record.yml). Overlapping shifts both record, so dedupe when loading. Gaps are flagged in `meta/<shift>/gaps.csv.gz`, never filled in.

## Where this stands

The recorder runs on a sandbox that pauses when nothing is using it, so about a third of wall time is missing. The gaps are flagged, not interpolated. Moving the recorder to a host that stays up is the next job. Rewards are excluded from the verdict, because at paper size they are small and the $1 daily payout floor forfeits most of them.

## License

MIT. See [LICENSE](LICENSE).
