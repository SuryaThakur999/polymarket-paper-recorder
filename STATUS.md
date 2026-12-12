# Recorder status

Shift `20261212T0815-48951198577`, updated 2026-12-12 13:16:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,280 events, 5,388 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,458 | 0 | 13:15:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,602 | 4 | 13:15:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 15,162 | 0 | 13:15:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,781 | 0 | 13:15:22 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,580 | 0 | 13:15:55 |
| Anthropic announces its own chip before 2028? | $100 | 4,182 | 0 | 13:15:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,065 | 0 | 13:16:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,110 | 1 | 13:15:57 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,340 | 0 | 13:15:28 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
