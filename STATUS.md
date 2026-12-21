# Recorder status

Shift `20261221T0454-50731258565`, updated 2026-12-21 10:40:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 99,873 events, 6,230 book snapshots, 71 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 17,592 | 2 | 10:39:38 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 22,040 | 0 | 10:39:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,713 | 0 | 10:39:36 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,611 | 0 | 10:39:30 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,106 | 0 | 10:39:17 |
| Anthropic announces its own chip before 2028? | $100 | 7,252 | 67 | 10:37:59 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 20,045 | 0 | 10:39:51 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,473 | 0 | 10:39:40 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,041 | 2 | 10:39:17 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
