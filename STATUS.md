# Recorder status

Shift `20261220T1017-50612393494`, updated 2026-12-20 15:04:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 88,466 events, 5,194 book snapshots, 13 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 16,281 | 5 | 15:04:12 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 8,398 | 0 | 15:04:13 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 16,788 | 0 | 15:04:13 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 9,149 | 2 | 15:04:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,395 | 2 | 15:03:57 |
| Anthropic announces its own chip before 2028? | $100 | 7,517 | 0 | 15:04:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,107 | 0 | 15:04:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,934 | 0 | 15:02:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,897 | 4 | 15:04:14 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
