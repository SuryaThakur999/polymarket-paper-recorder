# Recorder status

Shift `20261218T1040-50278086955`, updated 2026-12-18 13:41:02 UTC. Paper only, public data, no keys, no orders.

This shift so far: 49,062 events, 3,330 book snapshots, 2 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,503 | 0 | 13:40:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,147 | 0 | 13:40:58 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,518 | 2 | 13:40:46 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,913 | 0 | 13:40:44 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,662 | 0 | 13:40:55 |
| Anthropic announces its own chip before 2028? | $100 | 2,744 | 0 | 13:40:41 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,467 | 0 | 13:40:55 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,631 | 0 | 13:40:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,477 | 0 | 13:40:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
