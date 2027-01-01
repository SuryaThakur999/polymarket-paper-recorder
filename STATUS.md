# Recorder status

Shift `20270101T1341-53146489494`, updated 2027-01-01 16:12:20 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,905 events, 2,720 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,480 | 2 | 16:12:19 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 739 | 0 | 16:11:44 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 863 | 0 | 16:12:09 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 544 | 0 | 16:12:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,268 | 0 | 16:12:20 |
| Anthropic announces its own chip before 2028? | $100 | 10,238 | 0 | 16:12:20 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,804 | 0 | 16:12:19 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 341 | 0 | 16:08:34 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,628 | 0 | 16:12:17 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
