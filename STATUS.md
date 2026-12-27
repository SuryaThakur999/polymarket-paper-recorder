# Recorder status

Shift `20261227T1659-52141427216`, updated 2026-12-27 21:46:02 UTC. Paper only, public data, no keys, no orders.

This shift so far: 78,381 events, 5,202 book snapshots, 182 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 10,910 | 0 | 21:45:35 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,025 | 0 | 21:45:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 18,048 | 0 | 21:46:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,149 | 1 | 21:45:48 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,573 | 0 | 21:45:47 |
| Anthropic announces its own chip before 2028? | $100 | 12,290 | 162 | 21:46:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,375 | 0 | 21:46:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,604 | 13 | 21:44:29 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 17,409 | 6 | 21:45:48 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
