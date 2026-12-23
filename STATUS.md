# Recorder status

Shift `20261223T0603-51261877972`, updated 2026-12-23 07:03:46 UTC. Paper only, public data, no keys, no orders.

This shift so far: 12,642 events, 1,134 book snapshots, 2 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 491 | 0 | 07:03:38 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,507 | 0 | 07:03:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,396 | 0 | 07:03:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,271 | 2 | 07:03:44 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,477 | 0 | 07:03:31 |
| Anthropic announces its own chip before 2028? | $100 | 2,056 | 0 | 07:03:44 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,285 | 0 | 07:03:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 476 | 0 | 07:03:23 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 683 | 0 | 07:03:39 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
