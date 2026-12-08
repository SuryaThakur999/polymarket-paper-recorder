# Recorder status

Shift `20261208T1036-48041447979`, updated 2026-12-08 15:07:31 UTC. Paper only, public data, no keys, no orders.

This shift so far: 24,425 events, 4,908 book snapshots, 39 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 675 | 5 | 15:07:25 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 564 | 0 | 15:06:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,418 | 6 | 15:07:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,038 | 12 | 15:06:54 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,011 | 0 | 15:07:12 |
| Anthropic announces its own chip before 2028? | $100 | 3,991 | 4 | 15:07:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,137 | 4 | 15:07:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,792 | 4 | 15:07:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,799 | 4 | 15:07:30 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
