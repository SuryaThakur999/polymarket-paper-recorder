<p align="center">
  <img src="assets/readme-banner.png" alt="Cumulative order book depth for a recorded Polymarket market, with the project name above it" width="100%" />
</p>

<h1 align="center">polymarket-paper-recorder</h1>
<p align="center"><em>record the order books, replay a market maker, read the honest numbers.</em></p>

<p align="center">
  <img src="assets/hero-book-replay.gif" alt="Animated replay of eleven recorded order book snapshots for one market, bids in green, asks in red, with the reward band shaded" width="85%" />
</p>
<p align="center"><sub>Real data: eleven recorded snapshots of one market over about twelve minutes, replayed one per frame.</sub></p>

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

<p align="center"><sub><a href="#quick-start">Quick start</a> · <a href="#how-it-works">How it works</a> · <a href="#what-you-get">What you get</a> · <a href="#live-recording">Live recording</a> · <a href="#data">Data</a> · <a href="#known-limits">Known limits</a> · <a href="#license">License</a></sub></p>
---

## Quick start

```bash
git clone https://github.com/SuryaThakur999/polymarket-paper-recorder
cd polymarket-paper-recorder/paper-bot
python3 -m pytest -q tests                              # 34 tests
python3 scripts/replay_recorder.py ../data/sample       # replay 12 minutes of real books
```

Python 3.10+, standard library plus pytest. No keys. The sample in `data/sample/` is the first 12 minutes the recorder captured, so the replay runs in seconds.

## Why

Polymarket pays liquidity rewards to people who keep two-sided quotes near the midpoint. Whether that pays after you get picked off by informed traders is the open question, and the only way to answer it without risking money is to record the real books and simulate.

Two honest things up front:

- **It costs $0 to run.** Public endpoints only. No API keys, no wallet, no signed requests, and no code path that places an order. Live trading from Germany is closed to new trades anyway, so paper is the only honest test.
- **There is no result yet.** The sample holds about 12 minutes of data and zero paper fills. The simulator refuses to give a verdict before 14 days of data, 100 paper fills and 20 percent quoted time.

## How it works

1. **Record.** `recorder.py` listens to the public market WebSocket and polls REST snapshots for 9 reward markets. Everything lands in SQLite (raw events, book snapshots, trades). Every outage goes into a gaps table and is never filled in.
2. **Export.** Tables are written as gzip CSV. `data/sample/` is a small real export; the full stream is on the [`data` branch](../../tree/data).
3. **Replay.** `paper-bot/` feeds the recorded books and trades to a paper engine that quotes both sides under two fill models, pessimistic and optimistic, with a risk layer that can pull quotes.
4. **Read the numbers.** Each market prints its book count, fills, estimated reward range and the share of time it was quoting. A PnL figure never appears without its fill count next to it.

This is the real output of step 3 on the sample:

<p align="center">
  <img src="assets/walkthrough-replay.png" alt="Terminal output of replay_recorder.py on the sample: nine markets, zero fills, verdict NO_VERDICT_INSUFFICIENT_DATA" width="100%" />
</p>

Zero fills and no verdict is the correct answer for 12 minutes of data. The point of the screenshot is the layout: you can see at a glance whether a market was quoted, whether there were gaps, and whether anything filled.

## What you get

| Output | Where |
|---|---|
| Raw order book, trade and event history for 9 markets, with gaps flagged | `data` branch, `data/sample/` |
| Reward estimate per market as a range (pooled vs per-level split, neither is a bound) | `replay_recorder.py` |
| Paper PnL under pessimistic and optimistic fills, with fills and quoted share | `replay_recorder.py` |
| A strategy file, challengers and a weekly review for the 14-day run | `paper-bot/strategy/`, `paper-bot/scripts/weekly_review.py` |
| A go / no-go gate that refuses early verdicts | `paper-bot/GO_NO_GO.md` |

## What's in the box

| Path | What it is |
|---|---|
| `recorder.py` | The recorder. |
| `run_forever.sh`, `ensure_running.sh`, `health.sh` | Restart the recorder if it dies. |
| `select_markets.py`, `pick.py` | How the 9 markets were chosen: quiet, long-dated, no crypto ladders. |
| `publish.py`, `status_page.py`, `github_sync.sh` | Build a static status page and push the table exports to `data/exports/`. |
| `.github/workflows/record.yml`, `actions/` | The GitHub Actions recorder. |
| `paper-bot/` | The simulator: paper engine, reward formula, risk layer, A/B harness, tests. See its README. |

## Live recording

Recording runs on GitHub Actions, free, no keys: [record.yml](.github/workflows/record.yml). A new shift starts every 5 hours and records for 5h45m, so two recorders overlap at every hand-off and no minute goes uncovered. Each shift pushes its new rows every 15 minutes to the [`data` branch](../../tree/data) as gzip CSV. Current numbers: [STATUS.md](../../blob/data/STATUS.md). Runs: [Actions](../../actions/workflows/record.yml). Overlapping shifts both record, so dedupe when loading. Gaps are flagged in `meta/<shift>/gaps.csv.gz`, never filled in.

## Data

`data/exports/` and `data/sample/` hold gzip CSVs, a `schema.sql` and column notes. Times are epoch milliseconds, UTC. Skip the minutes listed in `gap_minutes` when you compute any rate or uptime. The Actions recorder started on 7 December 2026, so the `data` branch is short today.

## Known limits

- **No profit claim.** Nothing here shows the strategy makes money. That needs 14 days, 100 fills and 20 percent quoted time.
- **Gaps.** The first recorder ran on a sandbox that pauses when idle, so about a third of wall time is missing. The Actions recorder with overlapping shifts is meant to fix that. It is new and has not yet shown it holds.
- **Rewards are excluded from the verdict.** At paper size they are small and the $1 daily payout floor forfeits most of them.
- **Fill models bracket reality, they do not measure it.** Pessimistic and optimistic are two runs of the strategy, so with the risk gates on the optimistic PnL is not guaranteed to be at least the pessimistic one.
- **Not handled yet.** A cumulative slow-bleed stop, and automatic detection of resolution disputes (there is only a hook).
- **Live trading is not possible from Germany**, and nothing here places orders.

## License

MIT. See [LICENSE](LICENSE).
