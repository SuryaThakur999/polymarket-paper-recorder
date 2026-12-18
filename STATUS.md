# Recorder status

Shift `20261218T1040-50278086955`, updated 2026-12-18 12:40:50 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,352 events, 2,250 book snapshots, 2 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,791 | 0 | 12:40:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,348 | 0 | 12:40:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,427 | 2 | 12:40:49 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,242 | 0 | 12:40:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,073 | 0 | 12:40:22 |
| Anthropic announces its own chip before 2028? | $100 | 1,800 | 0 | 12:40:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,992 | 0 | 12:40:43 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,730 | 0 | 12:40:34 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,949 | 0 | 12:40:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
