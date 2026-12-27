# Recorder status

Shift `20261226T2201-52015081439`, updated 2026-12-27 00:48:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,901 events, 3,002 book snapshots, 26 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,702 | 0 | 00:47:24 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 668 | 0 | 00:47:24 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,179 | 0 | 00:48:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 582 | 0 | 00:47:30 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,188 | 0 | 00:48:12 |
| Anthropic announces its own chip before 2028? | $100 | 6,081 | 0 | 00:48:08 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,333 | 26 | 00:48:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,475 | 0 | 00:48:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,693 | 0 | 00:48:10 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
