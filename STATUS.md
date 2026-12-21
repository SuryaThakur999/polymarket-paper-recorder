# Recorder status

Shift `20261221T0454-50731258565`, updated 2026-12-21 09:40:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 86,893 events, 5,168 book snapshots, 71 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 15,268 | 2 | 09:40:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 19,721 | 0 | 09:40:33 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,353 | 0 | 09:40:34 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,015 | 0 | 09:40:29 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,724 | 0 | 09:39:44 |
| Anthropic announces its own chip before 2028? | $100 | 6,525 | 67 | 09:40:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 17,286 | 0 | 09:40:23 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,485 | 0 | 09:40:34 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,516 | 2 | 09:40:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
