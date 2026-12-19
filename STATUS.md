# Recorder status

Shift `20261219T1027-50476225600`, updated 2026-12-19 15:58:42 UTC. Paper only, public data, no keys, no orders.

This shift so far: 74,314 events, 5,958 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,496 | 2 | 15:58:39 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,414 | 2 | 15:57:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 18,551 | 16 | 15:58:41 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,756 | 2 | 15:58:33 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,611 | 0 | 15:58:05 |
| Anthropic announces its own chip before 2028? | $100 | 7,866 | 0 | 15:58:41 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,194 | 6 | 15:58:13 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,856 | 4 | 15:57:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,570 | 8 | 15:58:32 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
