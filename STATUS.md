# Recorder status

Shift `20261230T1906-52819810650`, updated 2026-12-30 22:08:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 32,236 events, 3,268 book snapshots, 36 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,602 | 0 | 22:07:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 28 | 0 | 22:00:24 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,020 | 2 | 22:08:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,611 | 0 | 22:08:00 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,593 | 0 | 22:07:48 |
| Anthropic announces its own chip before 2028? | $100 | 9,510 | 0 | 22:07:55 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,714 | 0 | 22:07:28 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 736 | 0 | 22:08:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,422 | 34 | 22:07:58 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
