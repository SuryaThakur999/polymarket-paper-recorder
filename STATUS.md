# Recorder status

Shift `20261226T2201-52015075550`, updated 2026-12-27 00:18:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 24,024 events, 2,462 book snapshots, 26 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,351 | 0 | 00:17:47 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 599 | 0 | 00:16:27 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,185 | 0 | 00:17:49 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 505 | 0 | 00:18:02 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,754 | 0 | 00:18:04 |
| Anthropic announces its own chip before 2028? | $100 | 5,215 | 0 | 00:18:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,294 | 26 | 00:18:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,281 | 0 | 00:18:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,840 | 0 | 00:17:56 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
