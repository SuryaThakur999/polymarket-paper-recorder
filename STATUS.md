# Recorder status

Shift `20261208T1645-48109867054`, updated 2026-12-08 20:46:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 27,120 events, 4,340 book snapshots, 20 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,175 | 0 | 20:44:36 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 664 | 0 | 20:45:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,469 | 0 | 20:46:12 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,339 | 14 | 20:45:47 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,822 | 0 | 20:46:15 |
| Anthropic announces its own chip before 2028? | $100 | 3,381 | 0 | 20:45:54 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,607 | 0 | 20:46:12 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,520 | 2 | 20:45:30 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,143 | 4 | 20:45:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
