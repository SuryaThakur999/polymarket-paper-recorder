# Recorder status

Shift `20270101T1951-53190705683`, updated 2027-01-01 22:37:57 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,736 events, 2,994 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,790 | 0 | 22:36:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,560 | 0 | 22:37:50 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 899 | 0 | 22:37:55 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 998 | 0 | 22:37:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,801 | 0 | 22:37:55 |
| Anthropic announces its own chip before 2028? | $100 | 3,967 | 0 | 22:37:57 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,964 | 0 | 22:37:57 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,653 | 0 | 22:37:29 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,104 | 7 | 22:37:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
