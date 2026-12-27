# Recorder status

Shift `20261227T1228-52108578341`, updated 2026-12-27 15:00:25 UTC. Paper only, public data, no keys, no orders.

This shift so far: 48,343 events, 2,712 book snapshots, 32 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,394 | 0 | 15:00:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,371 | 0 | 15:00:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,763 | 0 | 15:00:22 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,576 | 0 | 15:00:05 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 238 | 0 | 15:00:19 |
| Anthropic announces its own chip before 2028? | $100 | 14,824 | 18 | 15:00:23 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,427 | 0 | 15:00:24 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,841 | 14 | 15:00:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,911 | 0 | 15:00:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
