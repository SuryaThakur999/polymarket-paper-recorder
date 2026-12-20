# Recorder status

Shift `20261220T1017-50612393494`, updated 2026-12-20 15:49:25 UTC. Paper only, public data, no keys, no orders.

This shift so far: 100,752 events, 6,004 book snapshots, 13 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 19,202 | 5 | 15:49:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,339 | 0 | 15:49:19 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 18,367 | 0 | 15:49:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 10,475 | 2 | 15:49:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,826 | 2 | 15:49:19 |
| Anthropic announces its own chip before 2028? | $100 | 9,349 | 0 | 15:49:20 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,592 | 0 | 15:49:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,022 | 0 | 15:49:25 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,580 | 4 | 15:49:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
