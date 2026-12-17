# Recorder status

Shift `20261217T1945-50141794402`, updated 2026-12-17 20:00:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 5,622 events, 292 book snapshots, 19 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 208 | 0 | 19:59:53 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 203 | 0 | 19:59:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 458 | 0 | 20:00:35 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 459 | 7 | 20:00:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 227 | 0 | 20:00:24 |
| Anthropic announces its own chip before 2028? | $100 | 163 | 0 | 20:00:26 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 263 | 0 | 20:00:31 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,389 | 0 | 20:00:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 252 | 12 | 20:00:30 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
