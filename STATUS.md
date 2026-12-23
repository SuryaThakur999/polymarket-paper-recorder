# Recorder status

Shift `20261223T0603-51261877972`, updated 2026-12-23 09:04:08 UTC. Paper only, public data, no keys, no orders.

This shift so far: 37,754 events, 3,330 book snapshots, 2 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,194 | 0 | 09:04:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10,525 | 0 | 09:04:08 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,578 | 0 | 09:04:05 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,517 | 2 | 09:03:49 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,222 | 0 | 09:04:07 |
| Anthropic announces its own chip before 2028? | $100 | 4,452 | 0 | 09:04:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,321 | 0 | 09:03:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,333 | 0 | 08:58:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,612 | 0 | 09:03:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
