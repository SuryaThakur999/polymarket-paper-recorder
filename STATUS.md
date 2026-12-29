# Recorder status

Shift `20261229T1327-52530541586`, updated 2026-12-29 15:28:19 UTC. Paper only, public data, no keys, no orders.

This shift so far: 26,423 events, 2,256 book snapshots, 10 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,892 | 6 | 15:24:44 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 290 | 0 | 15:28:19 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,414 | 1 | 15:28:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,506 | 0 | 15:28:16 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 481 | 0 | 15:28:11 |
| Anthropic announces its own chip before 2028? | $100 | 7,550 | 0 | 15:28:10 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,314 | 0 | 15:28:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 309 | 2 | 15:26:25 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,667 | 1 | 15:28:14 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
