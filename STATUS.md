# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 03:11:21 UTC. Paper only, public data, no keys, no orders.

This shift so far: 19,465 events, 1,892 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,867 | 0 | 03:11:18 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,256 | 0 | 03:11:18 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,787 | 2 | 03:11:20 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,265 | 0 | 03:11:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 830 | 0 | 03:10:51 |
| Anthropic announces its own chip before 2028? | $100 | 4,977 | 0 | 03:11:10 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,148 | 0 | 03:11:18 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 619 | 0 | 03:11:18 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,716 | 3 | 03:11:21 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
