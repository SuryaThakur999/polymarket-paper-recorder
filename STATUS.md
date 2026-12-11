# Recorder status

Shift `20261210T2240-48664799988`, updated 2026-12-11 00:10:58 UTC. Paper only, public data, no keys, no orders.

This shift so far: 10,544 events, 1,718 book snapshots, 12 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 155 | 0 | 00:09:49 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,567 | 0 | 00:10:19 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 878 | 0 | 00:10:51 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,088 | 1 | 00:09:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,275 | 0 | 00:10:51 |
| Anthropic announces its own chip before 2028? | $100 | 853 | 0 | 00:10:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,458 | 5 | 00:10:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,251 | 2 | 00:10:56 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,019 | 4 | 00:10:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
