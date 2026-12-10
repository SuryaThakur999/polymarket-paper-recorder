# Recorder status

Shift `20261210T1736-48606099410`, updated 2026-12-10 23:21:21 UTC. Paper only, public data, no keys, no orders.

This shift so far: 39,688 events, 6,200 book snapshots, 35 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 886 | 0 | 23:19:54 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,111 | 8 | 23:21:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,248 | 8 | 23:21:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,744 | 2 | 23:20:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 9,029 | 0 | 23:20:55 |
| Anthropic announces its own chip before 2028? | $100 | 3,826 | 0 | 23:21:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,704 | 9 | 23:20:48 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,815 | 4 | 23:21:02 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,325 | 4 | 23:20:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
