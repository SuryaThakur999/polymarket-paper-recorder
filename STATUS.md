# Recorder status

Shift `20261223T1115-51318418396`, updated 2026-12-23 13:16:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 33,313 events, 2,220 book snapshots, 6 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,045 | 0 | 13:15:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,225 | 0 | 13:16:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,965 | 0 | 13:15:59 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,314 | 0 | 13:15:50 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,711 | 0 | 13:15:58 |
| Anthropic announces its own chip before 2028? | $100 | 2,472 | 0 | 13:15:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,957 | 0 | 13:15:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 86 | 0 | 13:10:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,538 | 6 | 13:15:53 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
