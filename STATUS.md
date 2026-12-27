# Recorder status

Shift `20261227T1229-52108583638`, updated 2026-12-27 15:00:29 UTC. Paper only, public data, no keys, no orders.

This shift so far: 48,349 events, 2,766 book snapshots, 32 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,396 | 0 | 15:00:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,373 | 0 | 15:00:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,752 | 0 | 15:00:26 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,578 | 0 | 15:00:05 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 240 | 0 | 15:00:19 |
| Anthropic announces its own chip before 2028? | $100 | 14,834 | 18 | 15:00:29 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,428 | 0 | 15:00:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,822 | 14 | 15:00:27 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,926 | 0 | 15:00:30 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
