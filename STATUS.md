# Recorder status

Shift `20261218T0526-50232183401`, updated 2026-12-18 10:42:42 UTC. Paper only, public data, no keys, no orders.

This shift so far: 90,306 events, 5,728 book snapshots, 24 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 13,736 | 0 | 10:42:37 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10,125 | 0 | 10:42:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 27,050 | 4 | 10:42:41 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,294 | 6 | 10:42:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 11,430 | 10 | 10:42:42 |
| Anthropic announces its own chip before 2028? | $100 | 2,903 | 2 | 10:42:28 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,751 | 2 | 10:42:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,273 | 0 | 10:42:42 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,744 | 0 | 10:42:38 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
