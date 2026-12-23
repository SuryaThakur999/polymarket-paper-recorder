# Recorder status

Shift `20261223T0205-51224540124`, updated 2026-12-23 07:21:41 UTC. Paper only, public data, no keys, no orders.

This shift so far: 74,915 events, 5,676 book snapshots, 12 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,290 | 0 | 07:19:34 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 17,376 | 5 | 07:21:41 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,259 | 0 | 07:21:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,694 | 5 | 07:21:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,947 | 0 | 07:21:29 |
| Anthropic announces its own chip before 2028? | $100 | 13,268 | 2 | 07:21:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,486 | 0 | 07:21:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,896 | 0 | 07:21:38 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,699 | 0 | 07:21:40 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
