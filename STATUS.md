# Recorder status

Shift `20261218T1040-50278086955`, updated 2026-12-18 12:25:48 UTC. Paper only, public data, no keys, no orders.

This shift so far: 32,433 events, 1,980 book snapshots, 2 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,364 | 0 | 12:25:47 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,216 | 0 | 12:25:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,455 | 2 | 12:25:40 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,124 | 0 | 12:25:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,872 | 0 | 12:25:37 |
| Anthropic announces its own chip before 2028? | $100 | 1,548 | 0 | 12:25:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,297 | 0 | 12:25:41 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,072 | 0 | 12:25:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,485 | 0 | 12:25:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
