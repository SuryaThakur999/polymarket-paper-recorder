# Recorder status

Shift `20261222T0209-50951288913`, updated 2026-12-22 07:55:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 100,902 events, 6,276 book snapshots, 43 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,625 | 0 | 07:54:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10,112 | 0 | 07:55:13 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,292 | 0 | 07:55:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,737 | 12 | 07:54:53 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,286 | 0 | 07:54:42 |
| Anthropic announces its own chip before 2028? | $100 | 19,892 | 31 | 07:55:14 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 23,871 | 0 | 07:54:50 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 546 | 0 | 07:53:56 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,541 | 0 | 07:55:11 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
