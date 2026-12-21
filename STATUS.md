# Recorder status

Shift `20261220T2335-50695530485`, updated 2026-12-21 04:36:47 UTC. Paper only, public data, no keys, no orders.

This shift so far: 86,367 events, 5,422 book snapshots, 37 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 15,431 | 0 | 04:36:44 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 18,467 | 0 | 04:36:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,150 | 1 | 04:35:55 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,288 | 0 | 04:36:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,306 | 1 | 04:36:45 |
| Anthropic announces its own chip before 2028? | $100 | 8,687 | 19 | 04:36:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 17,529 | 0 | 04:36:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,485 | 0 | 04:36:46 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,024 | 16 | 04:36:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
