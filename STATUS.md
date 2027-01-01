# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-01 23:59:25 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,949 events, 2,432 book snapshots, 3 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,182 | 0 | 23:58:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,732 | 0 | 23:59:24 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,671 | 0 | 23:59:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 705 | 0 | 23:58:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,257 | 0 | 23:59:10 |
| Anthropic announces its own chip before 2028? | $100 | 3,938 | 0 | 23:59:23 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,317 | 0 | 23:59:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,048 | 0 | 23:59:23 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,099 | 3 | 23:59:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
