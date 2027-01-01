# Recorder status

Shift `20270101T0722-53106303897`, updated 2027-01-01 11:38:30 UTC. Paper only, public data, no keys, no orders.

This shift so far: 38,362 events, 4,656 book snapshots, 56 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,460 | 0 | 11:38:05 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,386 | 2 | 11:36:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,560 | 0 | 11:37:40 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 901 | 0 | 11:38:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,999 | 0 | 11:38:26 |
| Anthropic announces its own chip before 2028? | $100 | 11,865 | 7 | 11:38:21 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,290 | 17 | 11:38:30 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,415 | 17 | 11:37:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,486 | 13 | 11:38:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
