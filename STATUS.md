# Recorder status

Shift `20261210T0418-48470941865`, updated 2026-12-10 09:19:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 28,453 events, 5,380 book snapshots, 17 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,385 | 2 | 09:17:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 463 | 1 | 09:16:34 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,606 | 2 | 09:19:05 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,205 | 10 | 09:19:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,950 | 0 | 09:19:12 |
| Anthropic announces its own chip before 2028? | $100 | 4,114 | 0 | 09:19:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,126 | 0 | 09:18:52 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 994 | 0 | 09:18:34 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,611 | 2 | 09:19:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
