# Recorder status

Shift `20261208T1645-48109867054`, updated 2026-12-08 22:16:30 UTC. Paper only, public data, no keys, no orders.

This shift so far: 35,420 events, 5,990 book snapshots, 50 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,310 | 0 | 22:13:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,005 | 0 | 22:16:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,035 | 0 | 22:15:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,526 | 22 | 22:15:32 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,453 | 10 | 22:16:26 |
| Anthropic announces its own chip before 2028? | $100 | 4,549 | 0 | 22:16:25 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,176 | 0 | 22:16:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,763 | 14 | 22:14:48 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,603 | 4 | 22:16:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
