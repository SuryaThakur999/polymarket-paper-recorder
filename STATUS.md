# Recorder status

Shift `20261210T1736-48606099410`, updated 2026-12-10 22:52:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 34,775 events, 5,674 book snapshots, 31 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 818 | 0 | 22:47:51 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,041 | 8 | 22:52:02 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,951 | 8 | 22:52:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,238 | 2 | 22:50:44 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,683 | 0 | 22:51:17 |
| Anthropic announces its own chip before 2028? | $100 | 3,576 | 0 | 22:51:48 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,192 | 9 | 22:51:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,435 | 4 | 22:51:02 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,841 | 0 | 22:52:03 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
