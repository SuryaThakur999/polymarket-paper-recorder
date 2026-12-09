# Recorder status

Shift `20261209T0205-48210101490`, updated 2026-12-09 05:05:30 UTC. Paper only, public data, no keys, no orders.

This shift so far: 15,826 events, 3,262 book snapshots, 23 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 846 | 2 | 05:05:16 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 504 | 0 | 05:04:44 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,114 | 0 | 05:05:22 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 201 | 2 | 05:02:29 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,862 | 0 | 05:05:22 |
| Anthropic announces its own chip before 2028? | $100 | 1,996 | 2 | 05:05:25 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,472 | 12 | 05:05:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,261 | 5 | 05:04:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 570 | 0 | 05:05:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
