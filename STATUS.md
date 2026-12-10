# Recorder status

Shift `20261210T0418-48470950826`, updated 2026-12-10 09:34:25 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,436 events, 5,726 book snapshots, 21 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,428 | 2 | 09:33:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 489 | 1 | 09:30:44 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,781 | 2 | 09:32:35 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,791 | 14 | 09:33:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,271 | 0 | 09:34:13 |
| Anthropic announces its own chip before 2028? | $100 | 4,255 | 0 | 09:33:56 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,244 | 0 | 09:34:22 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,447 | 0 | 09:34:21 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,730 | 2 | 09:34:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
