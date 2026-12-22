# Recorder status

Shift `20261222T0724-50999743247`, updated 2026-12-22 10:10:31 UTC. Paper only, public data, no keys, no orders.

This shift so far: 49,383 events, 3,020 book snapshots, 27 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,573 | 0 | 10:09:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,531 | 0 | 10:10:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,933 | 0 | 10:09:50 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,522 | 0 | 10:10:19 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,896 | 0 | 10:10:28 |
| Anthropic announces its own chip before 2028? | $100 | 7,879 | 7 | 10:10:14 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,890 | 0 | 10:10:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 129 | 0 | 10:07:12 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,030 | 20 | 10:10:28 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
