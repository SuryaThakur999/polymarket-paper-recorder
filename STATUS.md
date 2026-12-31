# Recorder status

Shift `20261230T2125-52843134715`, updated 2026-12-31 00:12:32 UTC. Paper only, public data, no keys, no orders.

This shift so far: 27,025 events, 2,998 book snapshots, 13 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,441 | 2 | 00:12:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 221 | 5 | 00:12:31 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,513 | 2 | 00:12:14 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,942 | 0 | 00:12:32 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,690 | 0 | 00:12:19 |
| Anthropic announces its own chip before 2028? | $100 | 11,238 | 0 | 00:12:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,893 | 0 | 00:12:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 808 | 0 | 00:12:29 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,279 | 4 | 00:12:20 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
