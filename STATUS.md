# Recorder status

Shift `20261213T1108-49102056335`, updated 2026-12-13 16:54:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 53,407 events, 6,268 book snapshots, 58 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,980 | 0 | 16:53:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,321 | 0 | 16:53:50 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,858 | 42 | 16:53:50 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 286 | 0 | 16:46:04 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 12,879 | 2 | 16:53:53 |
| Anthropic announces its own chip before 2028? | $100 | 3,705 | 8 | 16:53:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,116 | 0 | 16:53:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,046 | 0 | 16:53:32 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,216 | 6 | 16:53:36 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
