# Recorder status

Shift `20261224T1744-51637061987`, updated 2026-12-24 23:30:16 UTC. Paper only, public data, no keys, no orders.

This shift so far: 73,464 events, 6,212 book snapshots, 25 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 20,649 | 0 | 23:30:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,858 | 1 | 23:29:17 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,350 | 0 | 23:30:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,908 | 0 | 23:29:29 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,175 | 6 | 23:29:22 |
| Anthropic announces its own chip before 2028? | $100 | 14,705 | 18 | 23:29:59 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,989 | 0 | 23:29:45 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,713 | 0 | 23:20:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,117 | 0 | 23:30:07 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
