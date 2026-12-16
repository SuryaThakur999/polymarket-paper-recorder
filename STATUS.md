# Recorder status

Shift `20261216T1424-49819038894`, updated 2026-12-16 17:25:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,666 events, 3,352 book snapshots, 11 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,848 | 0 | 17:25:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,490 | 5 | 17:25:03 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,163 | 0 | 17:24:59 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,276 | 0 | 17:25:01 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,028 | 0 | 17:25:03 |
| Anthropic announces its own chip before 2028? | $100 | 3,777 | 0 | 17:25:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,649 | 6 | 17:25:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,987 | 0 | 17:24:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,448 | 0 | 17:24:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
