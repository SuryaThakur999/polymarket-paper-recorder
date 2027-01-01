# Recorder status

Shift `20270101T1327-53144937517`, updated 2027-01-01 16:28:18 UTC. Paper only, public data, no keys, no orders.

This shift so far: 28,063 events, 3,242 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,803 | 2 | 16:28:11 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,078 | 0 | 16:28:12 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,022 | 0 | 16:27:51 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 634 | 0 | 16:28:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,561 | 0 | 16:28:17 |
| Anthropic announces its own chip before 2028? | $100 | 11,951 | 0 | 16:28:14 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,348 | 0 | 16:28:10 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 401 | 0 | 16:26:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,265 | 0 | 16:28:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
