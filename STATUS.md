# Recorder status

Shift `20261208T1745-48122166332`, updated 2026-12-08 22:01:51 UTC. Paper only, public data, no keys, no orders.

This shift so far: 28,456 events, 4,620 book snapshots, 49 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 761 | 0 | 21:56:31 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 908 | 0 | 22:00:53 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,464 | 0 | 22:01:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,075 | 21 | 22:01:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,993 | 10 | 22:01:44 |
| Anthropic announces its own chip before 2028? | $100 | 3,295 | 0 | 22:01:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,762 | 0 | 22:01:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,442 | 14 | 22:01:43 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,756 | 4 | 22:01:38 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
