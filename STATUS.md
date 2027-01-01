# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 07:11:11 UTC. Paper only, public data, no keys, no orders.

This shift so far: 57,728 events, 6,172 book snapshots, 19 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,365 | 0 | 07:10:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,150 | 0 | 07:08:34 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,974 | 2 | 07:07:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,573 | 0 | 07:11:00 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,973 | 0 | 07:10:30 |
| Anthropic announces its own chip before 2028? | $100 | 14,798 | 0 | 07:11:06 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,341 | 6 | 07:10:40 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,638 | 0 | 07:09:54 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,916 | 11 | 07:11:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
