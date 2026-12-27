# Recorder status

Shift `20261227T1229-52108583638`, updated 2026-12-27 14:00:16 UTC. Paper only, public data, no keys, no orders.

This shift so far: 27,125 events, 1,674 book snapshots, 16 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,187 | 0 | 14:00:15 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 989 | 0 | 13:59:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,992 | 0 | 14:00:15 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 672 | 0 | 13:59:37 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 127 | 0 | 13:54:49 |
| Anthropic announces its own chip before 2028? | $100 | 9,218 | 16 | 14:00:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,661 | 0 | 14:00:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,123 | 0 | 13:59:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,156 | 0 | 14:00:14 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
