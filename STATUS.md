# Recorder status

Shift `20261223T0603-51261877972`, updated 2026-12-23 11:48:49 UTC. Paper only, public data, no keys, no orders.

This shift so far: 83,327 events, 6,316 book snapshots, 22 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,839 | 0 | 11:46:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 20,084 | 0 | 11:48:34 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,370 | 0 | 11:48:36 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,333 | 8 | 11:48:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,050 | 0 | 11:48:30 |
| Anthropic announces its own chip before 2028? | $100 | 8,075 | 0 | 11:48:28 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 16,152 | 8 | 11:48:17 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,765 | 0 | 11:35:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,659 | 6 | 11:48:34 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
