# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 03:56:28 UTC. Paper only, public data, no keys, no orders.

This shift so far: 29,938 events, 2,702 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,341 | 0 | 03:56:23 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,335 | 0 | 03:56:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,361 | 2 | 03:56:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,965 | 0 | 03:56:17 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,277 | 0 | 03:56:26 |
| Anthropic announces its own chip before 2028? | $100 | 6,488 | 0 | 03:56:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,758 | 0 | 03:56:26 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 707 | 0 | 03:56:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,706 | 3 | 03:56:26 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
