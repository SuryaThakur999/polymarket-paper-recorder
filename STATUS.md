# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-01 23:44:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 20,460 events, 2,162 book snapshots, 3 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,147 | 0 | 23:44:10 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,155 | 0 | 23:42:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,577 | 0 | 23:44:20 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 664 | 0 | 23:43:47 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,180 | 0 | 23:43:37 |
| Anthropic announces its own chip before 2028? | $100 | 3,453 | 0 | 23:44:16 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,912 | 0 | 23:44:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,791 | 0 | 23:44:16 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,581 | 3 | 23:44:11 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
