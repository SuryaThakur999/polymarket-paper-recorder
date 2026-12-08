# Recorder status

Shift `20261208T0424-47986338655`, updated 2026-12-08 06:40:13 UTC. Paper only, public data, no keys, no orders.

This shift so far: 10,376 events, 2,446 book snapshots, 21 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 263 | 3 | 06:39:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 351 | 0 | 06:40:08 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 185 | 0 | 06:39:45 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,369 | 2 | 06:40:12 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,284 | 0 | 06:40:10 |
| Anthropic announces its own chip before 2028? | $100 | 1,275 | 0 | 06:39:59 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,423 | 10 | 06:40:10 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 237 | 0 | 06:39:43 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,989 | 6 | 06:39:46 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
