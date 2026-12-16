# Recorder status

Shift `20261216T1424-49819038894`, updated 2026-12-16 19:10:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,873 events, 5,250 book snapshots, 20 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,449 | 0 | 19:10:09 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,481 | 5 | 19:08:13 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,752 | 0 | 19:09:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,820 | 0 | 19:10:19 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 9,353 | 0 | 19:10:11 |
| Anthropic announces its own chip before 2028? | $100 | 6,361 | 0 | 19:10:22 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,598 | 15 | 19:10:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,086 | 0 | 19:09:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,973 | 0 | 19:10:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
