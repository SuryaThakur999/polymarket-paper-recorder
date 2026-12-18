# Recorder status

Shift `20261218T1040-50278094991`, updated 2026-12-18 13:26:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 45,786 events, 3,024 book snapshots, 2 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,015 | 0 | 13:26:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,836 | 0 | 13:25:41 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,631 | 2 | 13:25:53 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,814 | 0 | 13:25:26 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,516 | 0 | 13:25:43 |
| Anthropic announces its own chip before 2028? | $100 | 2,495 | 0 | 13:25:43 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,999 | 0 | 13:26:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,384 | 0 | 13:25:57 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,096 | 0 | 13:26:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
