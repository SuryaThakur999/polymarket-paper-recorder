# Recorder status

Shift `20261210T0851-48508623101`, updated 2026-12-10 13:07:19 UTC. Paper only, public data, no keys, no orders.

This shift so far: 39,429 events, 4,672 book snapshots, 62 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 616 | 0 | 13:05:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 405 | 0 | 13:06:18 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,018 | 30 | 13:07:19 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,703 | 4 | 13:07:10 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,552 | 0 | 13:06:53 |
| Anthropic announces its own chip before 2028? | $100 | 2,971 | 0 | 13:07:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,961 | 20 | 13:07:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,812 | 0 | 13:05:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,391 | 8 | 13:07:03 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
