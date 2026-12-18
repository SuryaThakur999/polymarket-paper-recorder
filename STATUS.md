# Recorder status

Shift `20261218T1040-50278094991`, updated 2026-12-18 13:11:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,554 events, 2,754 book snapshots, 2 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,652 | 0 | 13:10:44 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,669 | 0 | 13:10:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,946 | 2 | 13:10:59 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,647 | 0 | 13:10:38 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,316 | 0 | 13:10:43 |
| Anthropic announces its own chip before 2028? | $100 | 2,270 | 0 | 13:10:51 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,272 | 0 | 13:10:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,114 | 0 | 13:10:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,668 | 0 | 13:10:54 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
