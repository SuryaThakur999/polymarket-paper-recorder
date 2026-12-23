# Recorder status

Shift `20261223T0603-51261877972`, updated 2026-12-23 11:04:31 UTC. Paper only, public data, no keys, no orders.

This shift so far: 66,528 events, 5,518 book snapshots, 16 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,479 | 0 | 11:04:13 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 16,262 | 0 | 11:04:12 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,208 | 0 | 11:04:25 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,625 | 8 | 11:04:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,380 | 0 | 11:04:23 |
| Anthropic announces its own chip before 2028? | $100 | 7,021 | 0 | 11:04:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,033 | 8 | 11:04:26 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,727 | 0 | 10:51:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,793 | 0 | 11:04:19 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
