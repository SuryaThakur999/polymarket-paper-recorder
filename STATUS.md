# Recorder status

Shift `20261223T0603-51261877972`, updated 2026-12-23 10:04:19 UTC. Paper only, public data, no keys, no orders.

This shift so far: 53,545 events, 4,402 book snapshots, 16 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,846 | 0 | 10:04:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 13,375 | 0 | 10:04:16 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,754 | 0 | 10:04:15 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,614 | 8 | 10:04:17 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,256 | 0 | 10:04:08 |
| Anthropic announces its own chip before 2028? | $100 | 5,394 | 0 | 10:04:08 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,163 | 8 | 10:04:18 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,576 | 0 | 09:48:32 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,567 | 0 | 10:04:04 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
