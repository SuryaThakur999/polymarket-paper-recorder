# Recorder status

Shift `20261210T0851-48508623101`, updated 2026-12-10 11:37:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 27,700 events, 3,032 book snapshots, 44 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 390 | 0 | 11:36:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 255 | 0 | 11:36:15 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,931 | 30 | 11:33:29 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,518 | 4 | 11:37:04 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,531 | 0 | 11:36:56 |
| Anthropic announces its own chip before 2028? | $100 | 1,997 | 0 | 11:36:57 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,006 | 2 | 11:37:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,440 | 0 | 11:36:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,632 | 8 | 11:36:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
