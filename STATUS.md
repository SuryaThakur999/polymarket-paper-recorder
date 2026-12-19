# Recorder status

Shift `20261219T0515-50447771108`, updated 2026-12-19 08:00:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 50,344 events, 3,026 book snapshots, 2 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,293 | 0 | 08:00:51 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,595 | 0 | 08:00:52 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,493 | 0 | 08:00:48 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,318 | 2 | 08:00:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,826 | 0 | 08:00:43 |
| Anthropic announces its own chip before 2028? | $100 | 4,500 | 0 | 08:00:42 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,750 | 0 | 08:00:49 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,368 | 0 | 08:00:48 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,201 | 0 | 08:00:46 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
