# Recorder status

Shift `20261223T1115-51318418396`, updated 2026-12-23 12:15:48 UTC. Paper only, public data, no keys, no orders.

This shift so far: 19,249 events, 1,140 book snapshots, 6 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,046 | 0 | 12:15:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,378 | 0 | 12:15:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,798 | 0 | 12:15:48 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 902 | 0 | 12:15:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 964 | 0 | 12:15:35 |
| Anthropic announces its own chip before 2028? | $100 | 1,451 | 0 | 12:15:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,427 | 0 | 12:15:16 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 35 | 0 | 11:40:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,248 | 6 | 12:15:48 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
