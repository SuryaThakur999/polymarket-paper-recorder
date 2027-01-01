# Recorder status

Shift `20270101T1951-53190705683`, updated 2027-01-01 21:07:42 UTC. Paper only, public data, no keys, no orders.

This shift so far: 10,297 events, 1,372 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 594 | 0 | 21:07:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,390 | 0 | 21:07:38 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 225 | 0 | 21:07:32 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 591 | 0 | 21:07:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 798 | 0 | 21:06:47 |
| Anthropic announces its own chip before 2028? | $100 | 1,953 | 0 | 21:07:39 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,925 | 0 | 21:07:41 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 779 | 0 | 21:07:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,042 | 4 | 21:07:34 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
