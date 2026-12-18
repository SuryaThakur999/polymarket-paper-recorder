# Recorder status

Shift `20261218T1040-50278094991`, updated 2026-12-18 15:41:31 UTC. Paper only, public data, no keys, no orders.

This shift so far: 74,658 events, 5,482 book snapshots, 15 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,470 | 0 | 15:41:25 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,903 | 0 | 15:41:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 22,544 | 2 | 15:41:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,691 | 0 | 15:41:24 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,040 | 4 | 15:40:02 |
| Anthropic announces its own chip before 2028? | $100 | 4,522 | 2 | 15:41:22 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,724 | 0 | 15:41:26 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 9,237 | 0 | 15:41:16 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,527 | 7 | 15:41:27 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
