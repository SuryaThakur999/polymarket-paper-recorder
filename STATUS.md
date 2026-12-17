# Recorder status

Shift `20261217T1643-50104591763`, updated 2026-12-17 22:00:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 64,046 events, 5,692 book snapshots, 53 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,591 | 0 | 22:00:21 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,791 | 0 | 22:00:18 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,509 | 0 | 22:00:14 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,625 | 29 | 22:00:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,563 | 0 | 22:00:05 |
| Anthropic announces its own chip before 2028? | $100 | 3,618 | 0 | 22:00:08 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,391 | 0 | 22:00:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 15,640 | 0 | 22:00:16 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,318 | 24 | 22:00:16 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
