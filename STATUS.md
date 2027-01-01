# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 01:56:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 5,386 events, 558 book snapshots, 3 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 685 | 0 | 01:55:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 614 | 0 | 01:55:41 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,241 | 0 | 01:56:08 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 319 | 0 | 01:56:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 251 | 0 | 01:55:48 |
| Anthropic announces its own chip before 2028? | $100 | 824 | 0 | 01:56:05 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 748 | 0 | 01:56:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 215 | 0 | 01:55:53 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 489 | 3 | 01:56:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
