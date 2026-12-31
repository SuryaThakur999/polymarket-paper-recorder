# Recorder status

Shift `20261230T2125-52843134715`, updated 2026-12-31 00:27:34 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,156 events, 3,268 book snapshots, 13 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,570 | 2 | 00:27:21 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 309 | 5 | 00:26:57 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,120 | 2 | 00:27:34 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,123 | 0 | 00:27:34 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,876 | 0 | 00:27:21 |
| Anthropic announces its own chip before 2028? | $100 | 12,539 | 0 | 00:27:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,095 | 0 | 00:27:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 988 | 0 | 00:27:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,536 | 4 | 00:27:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
