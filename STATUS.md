# Recorder status

Shift `20261211T2159-48884522996`, updated 2026-12-12 00:29:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 24,485 events, 2,702 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 650 | 0 | 00:29:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 659 | 2 | 00:29:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,874 | 0 | 00:29:31 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,268 | 0 | 00:29:37 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,497 | 0 | 00:29:36 |
| Anthropic announces its own chip before 2028? | $100 | 4,789 | 0 | 00:29:42 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,047 | 0 | 00:29:18 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,435 | 0 | 00:28:50 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,266 | 0 | 00:29:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
