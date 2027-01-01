# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 04:11:30 UTC. Paper only, public data, no keys, no orders.

This shift so far: 34,530 events, 2,972 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,456 | 0 | 04:11:19 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,536 | 0 | 04:09:08 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,636 | 2 | 04:11:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,110 | 0 | 04:11:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,385 | 0 | 04:07:13 |
| Anthropic announces its own chip before 2028? | $100 | 7,029 | 0 | 04:11:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,903 | 0 | 04:11:30 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 754 | 0 | 04:10:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,721 | 3 | 04:11:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
