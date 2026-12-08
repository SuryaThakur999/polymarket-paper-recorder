# Recorder status

Shift `20261208T1645-48109867054`, updated 2026-12-08 22:30:43 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,526 events, 6,252 book snapshots, 60 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,334 | 0 | 22:27:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,043 | 0 | 22:29:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,154 | 10 | 22:30:15 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,647 | 22 | 22:30:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,605 | 10 | 22:30:18 |
| Anthropic announces its own chip before 2028? | $100 | 4,900 | 0 | 22:30:21 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,274 | 0 | 22:30:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,773 | 14 | 22:29:18 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,796 | 4 | 22:30:19 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
