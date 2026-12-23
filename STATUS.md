# Recorder status

Shift `20261223T0205-51224540124`, updated 2026-12-23 04:21:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 31,410 events, 2,450 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,125 | 0 | 04:19:27 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,687 | 5 | 04:21:04 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,510 | 0 | 04:21:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,391 | 0 | 04:21:05 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,360 | 0 | 04:21:05 |
| Anthropic announces its own chip before 2028? | $100 | 6,352 | 2 | 04:21:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,505 | 0 | 04:20:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 877 | 0 | 04:20:54 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,603 | 0 | 04:21:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
