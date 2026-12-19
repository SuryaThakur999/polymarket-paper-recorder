# Recorder status

Shift `20261219T1027-50476229926`, updated 2026-12-19 15:28:54 UTC. Paper only, public data, no keys, no orders.

This shift so far: 68,384 events, 5,436 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 10,542 | 2 | 15:28:53 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,041 | 2 | 15:27:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,666 | 16 | 15:27:59 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,605 | 2 | 15:28:48 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,391 | 0 | 15:28:41 |
| Anthropic announces its own chip before 2028? | $100 | 6,987 | 0 | 15:28:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,657 | 6 | 15:28:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,886 | 4 | 15:28:46 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,609 | 8 | 15:28:53 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
