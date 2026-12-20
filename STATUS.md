# Recorder status

Shift `20261220T1017-50612398032`, updated 2026-12-20 13:33:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 61,629 events, 3,550 book snapshots, 7 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,253 | 5 | 13:33:47 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,466 | 0 | 13:33:54 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,317 | 0 | 13:33:47 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,230 | 0 | 13:33:48 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,061 | 2 | 13:33:52 |
| Anthropic announces its own chip before 2028? | $100 | 5,013 | 0 | 13:33:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,297 | 0 | 13:33:46 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,910 | 0 | 13:33:50 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,083 | 0 | 13:33:56 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
