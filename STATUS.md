# Recorder status

Shift `20261207T1215-47818158512`, updated 2026-12-07 14:00:57 UTC. Paper only, public data, no keys, no orders.

This shift so far: 8,262 events, 1,944 book snapshots, 49 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 46 | 0 | 13:43:14 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 179 | 7 | 13:51:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 411 | 7 | 14:00:45 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 920 | 0 | 13:58:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,953 | 0 | 14:00:26 |
| Anthropic announces its own chip before 2028? | $100 | 441 | 11 | 14:00:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,370 | 0 | 14:00:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,127 | 0 | 13:58:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,815 | 24 | 14:00:46 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
