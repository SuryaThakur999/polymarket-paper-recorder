# Recorder status

Shift `20261208T1036-48041447979`, updated 2026-12-08 15:37:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 28,488 events, 5,456 book snapshots, 47 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 680 | 5 | 15:21:52 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 742 | 8 | 15:37:11 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,576 | 6 | 15:36:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,443 | 12 | 15:35:10 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,920 | 0 | 15:37:36 |
| Anthropic announces its own chip before 2028? | $100 | 4,529 | 4 | 15:37:36 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,348 | 4 | 15:37:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,007 | 4 | 15:37:19 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,243 | 4 | 15:37:20 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
