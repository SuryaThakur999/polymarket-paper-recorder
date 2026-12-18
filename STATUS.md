# Recorder status

Shift `20261218T1040-50278086955`, updated 2026-12-18 14:41:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 63,422 events, 4,438 book snapshots, 15 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,260 | 0 | 14:41:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,072 | 0 | 14:41:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 18,844 | 2 | 14:41:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,379 | 0 | 14:40:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,754 | 4 | 14:41:06 |
| Anthropic announces its own chip before 2028? | $100 | 3,549 | 2 | 14:40:52 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,125 | 0 | 14:41:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,217 | 0 | 14:40:35 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,222 | 7 | 14:40:36 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
