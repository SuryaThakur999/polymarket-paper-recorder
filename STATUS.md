# Recorder status

Shift `20270101T1951-53190705683`, updated 2027-01-01 22:07:52 UTC. Paper only, public data, no keys, no orders.

This shift so far: 18,490 events, 2,454 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,552 | 0 | 22:07:44 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,514 | 0 | 22:07:52 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 660 | 0 | 22:07:44 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 926 | 0 | 22:07:22 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,465 | 0 | 22:07:19 |
| Anthropic announces its own chip before 2028? | $100 | 2,964 | 0 | 22:07:33 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,360 | 0 | 22:07:50 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,318 | 0 | 22:07:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,731 | 7 | 22:07:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
