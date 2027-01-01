# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 03:41:26 UTC. Paper only, public data, no keys, no orders.

This shift so far: 26,509 events, 2,432 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,197 | 0 | 03:41:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,962 | 0 | 03:40:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,233 | 2 | 03:41:24 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,712 | 0 | 03:41:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,127 | 0 | 03:41:00 |
| Anthropic announces its own chip before 2028? | $100 | 6,139 | 0 | 03:41:26 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,532 | 0 | 03:41:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 698 | 0 | 03:39:43 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,910 | 3 | 03:41:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
