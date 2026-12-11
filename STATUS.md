# Recorder status

Shift `20261211T0840-48746996012`, updated 2026-12-11 13:26:50 UTC. Paper only, public data, no keys, no orders.

This shift so far: 25,136 events, 5,234 book snapshots, 32 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 565 | 0 | 13:21:44 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,175 | 14 | 13:26:29 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,666 | 6 | 13:25:51 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,337 | 4 | 13:26:24 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,800 | 0 | 13:25:55 |
| Anthropic announces its own chip before 2028? | $100 | 4,656 | 0 | 13:26:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,329 | 0 | 13:24:23 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,471 | 2 | 13:26:50 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,137 | 6 | 13:26:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
