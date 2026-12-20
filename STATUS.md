# Recorder status

Shift `20261220T1017-50612393494`, updated 2026-12-20 13:34:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 61,566 events, 3,586 book snapshots, 7 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,244 | 5 | 13:33:47 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,470 | 0 | 13:33:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,322 | 0 | 13:34:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,197 | 0 | 13:33:48 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,051 | 2 | 13:33:52 |
| Anthropic announces its own chip before 2028? | $100 | 4,999 | 0 | 13:33:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,293 | 0 | 13:33:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,905 | 0 | 13:33:50 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,085 | 0 | 13:33:56 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
