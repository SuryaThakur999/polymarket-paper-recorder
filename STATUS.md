# Recorder status

Shift `20261210T2240-48664799988`, updated 2026-12-11 01:56:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 22,275 events, 3,608 book snapshots, 12 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 390 | 0 | 01:52:52 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,867 | 0 | 01:51:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,651 | 0 | 01:56:13 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,116 | 1 | 01:55:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,535 | 0 | 01:56:14 |
| Anthropic announces its own chip before 2028? | $100 | 1,880 | 0 | 01:55:42 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,719 | 5 | 01:56:07 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,026 | 2 | 01:56:03 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,091 | 4 | 01:55:38 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
