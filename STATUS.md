# Recorder status

Shift `20261210T2240-48664785924`, updated 2026-12-11 02:41:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 25,190 events, 4,366 book snapshots, 14 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 501 | 2 | 02:40:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,885 | 0 | 02:36:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,466 | 0 | 02:41:20 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,477 | 1 | 02:40:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,100 | 0 | 02:41:24 |
| Anthropic announces its own chip before 2028? | $100 | 2,325 | 0 | 02:41:05 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,966 | 5 | 02:41:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,146 | 2 | 02:39:35 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,324 | 4 | 02:41:20 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
