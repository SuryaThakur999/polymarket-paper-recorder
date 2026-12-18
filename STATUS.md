# Recorder status

Shift `20261218T1040-50278094991`, updated 2026-12-18 14:26:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 59,521 events, 4,132 book snapshots, 14 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,878 | 0 | 14:26:10 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,896 | 0 | 14:26:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,636 | 2 | 14:26:14 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,290 | 0 | 14:26:04 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,321 | 3 | 14:26:13 |
| Anthropic announces its own chip before 2028? | $100 | 3,382 | 2 | 14:25:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,778 | 0 | 14:26:10 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,574 | 0 | 14:25:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,766 | 7 | 14:26:07 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
