# Recorder status

Shift `20261211T0840-48746988222`, updated 2026-12-11 14:26:16 UTC. Paper only, public data, no keys, no orders.

This shift so far: 33,537 events, 6,276 book snapshots, 47 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,653 | 0 | 14:25:11 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,388 | 14 | 14:25:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,416 | 6 | 14:24:42 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,475 | 4 | 14:26:02 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,231 | 0 | 14:25:55 |
| Anthropic announces its own chip before 2028? | $100 | 5,377 | 0 | 14:25:40 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,727 | 0 | 14:25:48 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,836 | 2 | 14:24:49 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,434 | 21 | 14:25:46 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
