# Recorder status

Shift `20261230T1907-52819802098`, updated 2026-12-30 23:08:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,276 events, 4,350 book snapshots, 38 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,025 | 2 | 23:08:21 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 32 | 0 | 22:42:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,652 | 2 | 23:08:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,276 | 0 | 23:07:38 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,209 | 0 | 23:08:20 |
| Anthropic announces its own chip before 2028? | $100 | 14,024 | 0 | 23:08:20 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,413 | 0 | 23:08:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 971 | 0 | 23:08:22 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,674 | 34 | 23:08:14 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
