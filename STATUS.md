# Recorder status

Shift `20261218T1554-50331695536`, updated 2026-12-18 21:11:33 UTC. Paper only, public data, no keys, no orders.

This shift so far: 73,900 events, 5,708 book snapshots, 30 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 16,575 | 0 | 21:11:30 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,536 | 0 | 21:11:32 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 16,008 | 0 | 21:11:33 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,509 | 0 | 21:11:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,389 | 0 | 21:10:29 |
| Anthropic announces its own chip before 2028? | $100 | 4,252 | 0 | 21:11:29 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,124 | 30 | 21:11:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,506 | 0 | 21:11:31 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,001 | 0 | 21:11:27 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
