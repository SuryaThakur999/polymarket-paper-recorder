# Recorder status

Shift `20261219T0515-50447771108`, updated 2026-12-19 11:00:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 103,659 events, 6,298 book snapshots, 16 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 15,143 | 2 | 11:00:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 16,847 | 2 | 10:59:48 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 29,341 | 0 | 11:00:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,367 | 4 | 11:00:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,678 | 0 | 11:00:28 |
| Anthropic announces its own chip before 2028? | $100 | 8,339 | 0 | 11:00:18 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,786 | 6 | 11:00:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,751 | 2 | 11:00:24 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,407 | 0 | 11:00:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
