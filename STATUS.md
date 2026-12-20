# Recorder status

Shift `20261220T0503-50583890356`, updated 2026-12-20 09:04:31 UTC. Paper only, public data, no keys, no orders.

This shift so far: 64,396 events, 4,380 book snapshots, 8 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 9,202 | 0 | 09:04:24 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,153 | 0 | 09:04:28 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,344 | 2 | 09:04:26 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,264 | 0 | 09:04:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,851 | 0 | 09:04:30 |
| Anthropic announces its own chip before 2028? | $100 | 4,838 | 4 | 09:04:25 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,780 | 0 | 09:04:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,250 | 2 | 09:04:20 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,714 | 0 | 09:04:29 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
