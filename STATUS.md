# Recorder status

Shift `20261217T1643-50104591763`, updated 2026-12-17 21:45:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 61,424 events, 5,422 book snapshots, 53 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,230 | 0 | 21:45:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,454 | 0 | 21:45:16 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,851 | 0 | 21:45:22 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,539 | 29 | 21:44:54 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,263 | 0 | 21:45:21 |
| Anthropic announces its own chip before 2028? | $100 | 3,454 | 0 | 21:44:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,130 | 0 | 21:45:19 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 15,334 | 0 | 21:44:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,172 | 24 | 21:45:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
