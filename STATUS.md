# Recorder status

Shift `20261208T1745-48122166332`, updated 2026-12-08 23:02:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 33,052 events, 5,710 book snapshots, 59 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 849 | 0 | 23:00:05 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,161 | 0 | 23:01:58 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,923 | 10 | 23:02:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,544 | 21 | 23:00:42 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,888 | 10 | 23:02:00 |
| Anthropic announces its own chip before 2028? | $100 | 4,415 | 0 | 23:01:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,099 | 0 | 23:02:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,573 | 14 | 22:53:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,600 | 4 | 23:01:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
