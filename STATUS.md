# Recorder status

Shift `20261209T0204-48210091170`, updated 2026-12-09 06:05:27 UTC. Paper only, public data, no keys, no orders.

This shift so far: 22,404 events, 4,348 book snapshots, 29 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,037 | 2 | 06:04:16 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 681 | 0 | 06:05:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,573 | 0 | 06:04:55 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 386 | 2 | 06:03:04 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,702 | 0 | 06:05:27 |
| Anthropic announces its own chip before 2028? | $100 | 2,781 | 2 | 06:04:59 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,310 | 16 | 06:05:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,439 | 7 | 06:05:25 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,497 | 0 | 06:05:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
