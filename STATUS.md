# Recorder status

Shift `20270101T1951-53190705683`, updated 2027-01-01 20:37:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 6,148 events, 832 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 371 | 0 | 20:37:30 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 658 | 0 | 20:36:38 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 155 | 0 | 20:36:21 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 332 | 0 | 20:37:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 489 | 0 | 20:37:20 |
| Anthropic announces its own chip before 2028? | $100 | 1,262 | 0 | 20:37:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,071 | 0 | 20:37:30 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 441 | 0 | 20:37:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,369 | 4 | 20:37:33 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
