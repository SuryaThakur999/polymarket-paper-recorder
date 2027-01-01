# Recorder status

Shift `20270101T1341-53146489494`, updated 2027-01-01 15:42:15 UTC. Paper only, public data, no keys, no orders.

This shift so far: 19,579 events, 2,180 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,221 | 2 | 15:41:53 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 583 | 0 | 15:42:03 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 751 | 0 | 15:41:59 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 458 | 0 | 15:42:04 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 953 | 0 | 15:41:52 |
| Anthropic announces its own chip before 2028? | $100 | 8,035 | 0 | 15:42:12 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,184 | 0 | 15:42:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 290 | 0 | 15:40:47 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,104 | 0 | 15:42:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
