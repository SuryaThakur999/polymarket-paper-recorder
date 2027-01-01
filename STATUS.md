# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 01:41:08 UTC. Paper only, public data, no keys, no orders.

This shift so far: 2,438 events, 288 book snapshots, 3 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 267 | 0 | 01:41:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 317 | 0 | 01:40:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 568 | 0 | 01:41:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 156 | 0 | 01:41:06 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 97 | 0 | 01:41:05 |
| Anthropic announces its own chip before 2028? | $100 | 355 | 0 | 01:41:05 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 347 | 0 | 01:41:03 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 123 | 0 | 01:40:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 208 | 3 | 01:41:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
