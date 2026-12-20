# Recorder status

Shift `20261220T1017-50612393494`, updated 2026-12-20 16:03:39 UTC. Paper only, public data, no keys, no orders.

This shift so far: 104,766 events, 6,256 book snapshots, 13 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 20,514 | 5 | 16:03:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,657 | 0 | 16:03:14 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 18,936 | 0 | 16:03:26 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 10,580 | 2 | 16:03:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,046 | 2 | 16:03:12 |
| Anthropic announces its own chip before 2028? | $100 | 9,857 | 0 | 16:03:28 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,082 | 0 | 16:03:12 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,088 | 0 | 16:03:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,006 | 4 | 16:03:21 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
