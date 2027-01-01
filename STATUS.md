# Recorder status

Shift `20270101T1951-53190705683`, updated 2027-01-01 23:53:11 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,640 events, 4,326 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,225 | 0 | 23:53:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,355 | 0 | 23:52:03 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,105 | 0 | 23:52:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,517 | 0 | 23:52:46 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,414 | 0 | 23:52:39 |
| Anthropic announces its own chip before 2028? | $100 | 6,200 | 0 | 23:53:08 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,902 | 0 | 23:53:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,009 | 0 | 23:52:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,913 | 7 | 23:53:07 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
