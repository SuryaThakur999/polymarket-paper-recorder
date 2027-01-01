# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 05:26:43 UTC. Paper only, public data, no keys, no orders.

This shift so far: 45,204 events, 4,310 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,197 | 0 | 05:26:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,125 | 0 | 05:26:38 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,612 | 2 | 05:26:40 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,288 | 0 | 05:26:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,474 | 0 | 05:26:43 |
| Anthropic announces its own chip before 2028? | $100 | 10,899 | 0 | 05:26:17 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,004 | 6 | 05:26:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 959 | 0 | 05:26:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,646 | 3 | 05:26:40 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
