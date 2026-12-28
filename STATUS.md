# Recorder status

Shift `20261228T0612-52237484997`, updated 2026-12-28 10:43:47 UTC. Paper only, public data, no keys, no orders.

This shift so far: 68,604 events, 5,044 book snapshots, 89 trades, 4 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,591 | 0 | 10:43:47 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,311 | 0 | 10:43:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,034 | 0 | 10:43:36 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,481 | 0 | 10:43:03 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,435 | 0 | 10:43:22 |
| Anthropic announces its own chip before 2028? | $100 | 27,434 | 22 | 10:43:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,890 | 65 | 10:43:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,917 | 0 | 10:43:21 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 13,511 | 2 | 10:43:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
