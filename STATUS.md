# Recorder status

Shift `20261212T0815-48951203018`, updated 2026-12-12 14:00:29 UTC. Paper only, public data, no keys, no orders.

This shift so far: 49,378 events, 6,198 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,795 | 0 | 14:00:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,835 | 4 | 13:59:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,353 | 0 | 14:00:20 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,042 | 0 | 14:00:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,800 | 0 | 13:59:51 |
| Anthropic announces its own chip before 2028? | $100 | 4,712 | 0 | 13:59:48 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,513 | 0 | 14:00:17 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,285 | 2 | 14:00:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,043 | 0 | 14:00:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
