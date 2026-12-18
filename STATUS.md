# Recorder status

Shift `20261218T1040-50278086955`, updated 2026-12-18 15:56:30 UTC. Paper only, public data, no keys, no orders.

This shift so far: 76,880 events, 5,824 book snapshots, 15 trades, 4 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,732 | 0 | 15:56:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,202 | 0 | 15:56:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 23,440 | 2 | 15:56:18 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,778 | 0 | 15:55:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,095 | 4 | 15:56:24 |
| Anthropic announces its own chip before 2028? | $100 | 4,727 | 2 | 15:56:20 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,849 | 0 | 15:55:50 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 9,343 | 0 | 15:55:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,714 | 7 | 15:56:28 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
