# Recorder status

Shift `20261223T1115-51318418396`, updated 2026-12-23 16:16:38 UTC. Paper only, public data, no keys, no orders.

This shift so far: 73,728 events, 5,474 book snapshots, 50 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,286 | 0 | 16:14:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 13,684 | 0 | 16:16:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,630 | 0 | 16:16:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,611 | 4 | 16:16:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,093 | 0 | 16:16:32 |
| Anthropic announces its own chip before 2028? | $100 | 7,862 | 26 | 16:16:29 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 17,658 | 14 | 16:16:36 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,569 | 0 | 16:16:38 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,335 | 6 | 16:16:37 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
