# Recorder status

Shift `20261217T0059-49946377667`, updated 2026-12-17 06:44:33 UTC. Paper only, public data, no keys, no orders.

This shift so far: 59,918 events, 6,232 book snapshots, 72 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,663 | 0 | 06:44:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,041 | 0 | 06:44:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,576 | 15 | 06:44:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,217 | 0 | 06:44:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,527 | 0 | 06:43:50 |
| Anthropic announces its own chip before 2028? | $100 | 5,427 | 0 | 06:44:17 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,284 | 55 | 06:44:26 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,906 | 0 | 06:44:08 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,277 | 2 | 06:44:13 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
