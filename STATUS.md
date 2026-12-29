# Recorder status

Shift `20261229T1327-52530541586`, updated 2026-12-29 18:13:54 UTC. Paper only, public data, no keys, no orders.

This shift so far: 62,605 events, 5,200 book snapshots, 24 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,597 | 12 | 18:13:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 655 | 0 | 18:13:52 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,135 | 9 | 18:13:44 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,450 | 0 | 18:13:18 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,176 | 0 | 18:13:32 |
| Anthropic announces its own chip before 2028? | $100 | 18,375 | 0 | 18:13:48 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,880 | 0 | 18:13:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 712 | 2 | 18:12:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,625 | 1 | 18:13:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
