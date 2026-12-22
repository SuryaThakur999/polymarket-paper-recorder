# Recorder status

Shift `20261222T0102-50940718970`, updated 2026-12-22 05:49:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 88,800 events, 5,136 book snapshots, 31 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 13,860 | 0 | 05:48:59 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 8,838 | 0 | 05:48:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,673 | 0 | 05:48:59 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,468 | 17 | 05:48:17 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,856 | 0 | 05:48:55 |
| Anthropic announces its own chip before 2028? | $100 | 14,240 | 14 | 05:48:50 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 19,807 | 0 | 05:49:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 717 | 0 | 05:41:28 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,341 | 0 | 05:49:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
