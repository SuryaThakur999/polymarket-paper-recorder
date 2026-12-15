# Recorder status

Shift `20261215T1420-49561559937`, updated 2026-12-15 18:36:49 UTC. Paper only, public data, no keys, no orders.

This shift so far: 34,206 events, 4,636 book snapshots, 48 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,272 | 0 | 18:36:30 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,912 | 0 | 18:36:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,471 | 0 | 18:36:42 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 949 | 0 | 18:36:44 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,020 | 0 | 18:36:46 |
| Anthropic announces its own chip before 2028? | $100 | 3,882 | 2 | 18:36:05 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,975 | 32 | 18:36:13 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,375 | 0 | 18:35:42 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,350 | 14 | 18:36:47 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
