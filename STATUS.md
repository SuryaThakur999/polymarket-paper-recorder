# Recorder status

Shift `20261220T0503-50583890356`, updated 2026-12-20 10:04:42 UTC. Paper only, public data, no keys, no orders.

This shift so far: 83,966 events, 5,496 book snapshots, 8 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,708 | 0 | 10:04:38 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,515 | 0 | 10:04:28 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,756 | 2 | 10:04:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 10,337 | 0 | 10:04:39 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,081 | 0 | 10:04:39 |
| Anthropic announces its own chip before 2028? | $100 | 6,378 | 4 | 10:04:38 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 13,377 | 0 | 10:04:41 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,250 | 2 | 10:04:29 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,564 | 0 | 10:04:32 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
