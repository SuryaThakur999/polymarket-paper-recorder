# Recorder status

Shift `20261218T1040-50278094991`, updated 2026-12-18 14:56:23 UTC. Paper only, public data, no keys, no orders.

This shift so far: 66,345 events, 4,672 book snapshots, 15 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,597 | 0 | 14:56:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,232 | 0 | 14:54:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 20,136 | 2 | 14:56:20 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,461 | 0 | 14:55:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,876 | 4 | 14:56:16 |
| Anthropic announces its own chip before 2028? | $100 | 3,800 | 2 | 14:56:23 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,291 | 0 | 14:56:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,439 | 0 | 14:56:12 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,513 | 7 | 14:55:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
