# Recorder status

Shift `20261223T0205-51224549213`, updated 2026-12-23 07:21:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 74,938 events, 5,712 book snapshots, 12 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,292 | 0 | 07:19:34 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 17,380 | 5 | 07:21:44 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,263 | 0 | 07:21:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,700 | 5 | 07:21:45 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,949 | 0 | 07:21:29 |
| Anthropic announces its own chip before 2028? | $100 | 13,268 | 2 | 07:21:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,492 | 0 | 07:21:44 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,898 | 0 | 07:21:38 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,696 | 0 | 07:21:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
