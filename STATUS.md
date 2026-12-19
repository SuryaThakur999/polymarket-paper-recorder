# Recorder status

Shift `20261219T1027-50476225600`, updated 2026-12-19 15:43:39 UTC. Paper only, public data, no keys, no orders.

This shift so far: 71,259 events, 5,688 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 10,982 | 2 | 15:42:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,199 | 2 | 15:42:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 18,162 | 16 | 15:43:02 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,683 | 2 | 15:43:30 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,540 | 0 | 15:43:14 |
| Anthropic announces its own chip before 2028? | $100 | 7,330 | 0 | 15:43:17 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,926 | 6 | 15:43:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,407 | 4 | 15:43:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,030 | 8 | 15:43:33 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
