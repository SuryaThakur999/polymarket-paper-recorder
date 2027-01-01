# Recorder status

Shift `20270101T1951-53190705683`, updated 2027-01-01 21:22:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 11,851 events, 1,642 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 679 | 0 | 21:22:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,506 | 0 | 21:21:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 252 | 0 | 21:22:02 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 675 | 0 | 21:21:53 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 974 | 0 | 21:22:37 |
| Anthropic announces its own chip before 2028? | $100 | 2,182 | 0 | 21:22:40 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,227 | 0 | 21:22:31 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 915 | 0 | 21:22:29 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,441 | 4 | 21:22:43 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
