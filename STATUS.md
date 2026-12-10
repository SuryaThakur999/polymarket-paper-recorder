# Recorder status

Shift `20261210T2240-48664785924`, updated 2026-12-10 23:40:57 UTC. Paper only, public data, no keys, no orders.

This shift so far: 8,128 events, 1,142 book snapshots, 12 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 124 | 0 | 23:39:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,375 | 0 | 23:39:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 627 | 0 | 23:40:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 918 | 1 | 23:38:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 803 | 0 | 23:39:49 |
| Anthropic announces its own chip before 2028? | $100 | 626 | 0 | 23:40:55 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,040 | 5 | 23:40:56 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 776 | 2 | 23:40:53 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 839 | 4 | 23:40:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
