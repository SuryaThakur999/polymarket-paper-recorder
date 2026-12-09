# Recorder status

Shift `20261209T0204-48210091170`, updated 2026-12-09 07:05:38 UTC. Paper only, public data, no keys, no orders.

This shift so far: 32,851 events, 5,432 book snapshots, 33 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,306 | 2 | 07:04:44 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 908 | 0 | 07:05:32 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,909 | 2 | 07:05:33 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,666 | 4 | 07:05:19 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 10,294 | 0 | 07:05:35 |
| Anthropic announces its own chip before 2028? | $100 | 3,557 | 2 | 07:04:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,748 | 16 | 07:04:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,104 | 7 | 07:05:21 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,359 | 0 | 07:05:37 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
