# Recorder status

Shift `20261215T1420-49561559937`, updated 2026-12-15 20:06:02 UTC. Paper only, public data, no keys, no orders.

This shift so far: 48,406 events, 6,238 book snapshots, 48 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,628 | 0 | 20:05:53 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 8,442 | 0 | 20:05:53 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,184 | 0 | 20:05:54 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,572 | 0 | 20:05:47 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,694 | 0 | 20:05:47 |
| Anthropic announces its own chip before 2028? | $100 | 4,939 | 2 | 20:05:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,760 | 32 | 20:05:22 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,869 | 0 | 20:05:48 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,318 | 14 | 20:05:40 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
