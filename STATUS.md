# Recorder status

Shift `20261215T1934-49628773957`, updated 2026-12-16 00:05:17 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,399 events, 4,856 book snapshots, 17 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,936 | 0 | 00:05:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,662 | 0 | 00:05:15 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,110 | 0 | 00:05:16 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,922 | 2 | 00:04:29 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,793 | 0 | 00:04:39 |
| Anthropic announces its own chip before 2028? | $100 | 3,261 | 0 | 00:04:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,119 | 13 | 00:05:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,209 | 0 | 00:03:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,387 | 2 | 00:04:40 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
