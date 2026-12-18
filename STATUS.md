# Recorder status

Shift `20261218T1040-50278094991`, updated 2026-12-18 15:26:29 UTC. Paper only, public data, no keys, no orders.

This shift so far: 72,311 events, 5,212 book snapshots, 15 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,264 | 0 | 15:26:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,696 | 0 | 15:25:51 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 21,852 | 2 | 15:25:55 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,625 | 0 | 15:26:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,030 | 4 | 15:25:59 |
| Anthropic announces its own chip before 2028? | $100 | 4,267 | 2 | 15:26:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,640 | 0 | 15:26:19 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,547 | 0 | 15:26:16 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,390 | 7 | 15:26:20 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
