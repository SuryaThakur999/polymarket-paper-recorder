# Recorder status

Shift `20261220T2335-50695530485`, updated 2026-12-20 23:51:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 2,855 events, 288 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 691 | 0 | 23:50:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 279 | 0 | 23:50:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 534 | 1 | 23:50:44 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 115 | 0 | 23:50:43 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 124 | 1 | 23:51:00 |
| Anthropic announces its own chip before 2028? | $100 | 321 | 6 | 23:51:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 411 | 0 | 23:50:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 20 | 0 | 23:45:53 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 360 | 0 | 23:50:58 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
