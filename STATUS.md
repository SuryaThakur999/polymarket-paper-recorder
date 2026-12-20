# Recorder status

Shift `20261220T1017-50612393494`, updated 2026-12-20 14:19:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 74,445 events, 4,396 book snapshots, 7 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 13,331 | 5 | 14:19:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,490 | 0 | 14:18:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,743 | 0 | 14:18:55 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,736 | 0 | 14:19:01 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,890 | 2 | 14:19:05 |
| Anthropic announces its own chip before 2028? | $100 | 6,269 | 0 | 14:19:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,106 | 0 | 14:18:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,567 | 0 | 14:17:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,313 | 0 | 14:18:59 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
