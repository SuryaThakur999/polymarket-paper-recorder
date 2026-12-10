# Recorder status

Shift `20261210T0851-48508623101`, updated 2026-12-10 11:22:02 UTC. Paper only, public data, no keys, no orders.

This shift so far: 24,576 events, 2,758 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 359 | 0 | 11:21:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 246 | 0 | 11:20:53 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,891 | 30 | 11:19:24 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,546 | 4 | 11:20:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,275 | 0 | 11:21:49 |
| Anthropic announces its own chip before 2028? | $100 | 1,865 | 0 | 11:21:39 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,614 | 0 | 11:21:43 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,317 | 0 | 11:20:49 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,463 | 6 | 11:21:59 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
