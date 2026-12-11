# Recorder status

Shift `20261211T0840-48746988222`, updated 2026-12-11 12:56:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 22,180 events, 4,658 book snapshots, 32 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 507 | 0 | 12:55:04 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,015 | 14 | 12:52:32 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,098 | 6 | 12:56:05 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,844 | 4 | 12:54:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,564 | 0 | 12:54:36 |
| Anthropic announces its own chip before 2028? | $100 | 4,263 | 0 | 12:56:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,185 | 0 | 12:56:19 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,967 | 2 | 12:56:21 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,737 | 6 | 12:56:34 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
