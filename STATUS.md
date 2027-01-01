# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 05:56:48 UTC. Paper only, public data, no keys, no orders.

This shift so far: 49,270 events, 4,850 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,542 | 0 | 05:56:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,131 | 0 | 05:53:40 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,787 | 2 | 05:56:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,376 | 0 | 05:56:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,576 | 0 | 05:44:25 |
| Anthropic announces its own chip before 2028? | $100 | 12,412 | 0 | 05:56:44 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,451 | 6 | 05:56:24 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,241 | 0 | 05:55:54 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,754 | 3 | 05:56:39 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
