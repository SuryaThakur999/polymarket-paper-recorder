# Recorder status

Shift `20261218T1040-50278086955`, updated 2026-12-18 16:25:38 UTC. Paper only, public data, no keys, no orders.

This shift so far: 81,559 events, 6,358 book snapshots, 37 trades, 4 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 9,408 | 0 | 16:25:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,780 | 0 | 16:25:28 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 24,370 | 2 | 16:25:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,950 | 0 | 16:25:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,283 | 4 | 16:25:13 |
| Anthropic announces its own chip before 2028? | $100 | 5,044 | 2 | 16:25:21 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,740 | 22 | 16:25:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 9,980 | 0 | 16:25:23 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,004 | 7 | 16:25:19 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
