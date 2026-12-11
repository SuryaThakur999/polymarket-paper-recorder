# Recorder status

Shift `20261211T0840-48746996012`, updated 2026-12-11 10:41:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 12,165 events, 2,272 book snapshots, 22 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 162 | 0 | 10:38:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 505 | 12 | 10:40:44 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 326 | 0 | 10:40:40 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,105 | 4 | 10:41:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,946 | 0 | 10:41:05 |
| Anthropic announces its own chip before 2028? | $100 | 1,790 | 0 | 10:41:19 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,234 | 0 | 10:41:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,539 | 2 | 10:40:42 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,558 | 4 | 10:40:43 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
