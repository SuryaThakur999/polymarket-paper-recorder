# Recorder status

Shift `20261213T1108-49102060863`, updated 2026-12-13 16:24:40 UTC. Paper only, public data, no keys, no orders.

This shift so far: 47,172 events, 5,708 book snapshots, 56 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,688 | 0 | 16:23:47 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,397 | 0 | 16:24:14 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,395 | 40 | 16:24:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 257 | 0 | 16:12:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 10,435 | 2 | 16:24:39 |
| Anthropic announces its own chip before 2028? | $100 | 3,307 | 8 | 16:24:20 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,557 | 0 | 16:24:18 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,249 | 0 | 16:24:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,887 | 6 | 16:24:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
