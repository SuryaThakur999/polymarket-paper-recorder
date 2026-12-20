# Recorder status

Shift `20261220T0503-50583890356`, updated 2026-12-20 08:19:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 53,213 events, 3,534 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,221 | 0 | 08:19:19 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,025 | 0 | 08:18:58 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,048 | 2 | 08:19:20 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,498 | 0 | 08:19:04 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,913 | 0 | 08:19:06 |
| Anthropic announces its own chip before 2028? | $100 | 3,882 | 4 | 08:19:22 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,938 | 0 | 08:19:16 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,461 | 2 | 08:18:24 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,227 | 0 | 08:19:04 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
