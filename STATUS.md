# Recorder status

Shift `20261209T0204-48210091170`, updated 2026-12-09 04:05:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 10,006 events, 2,186 book snapshots, 9 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 522 | 2 | 04:04:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 336 | 0 | 04:04:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 729 | 0 | 04:04:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 134 | 2 | 04:04:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,031 | 0 | 04:05:00 |
| Anthropic announces its own chip before 2028? | $100 | 1,384 | 2 | 04:02:59 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,552 | 0 | 04:05:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,098 | 3 | 04:05:03 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 220 | 0 | 04:04:54 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
