# Recorder status

Shift `20261214T1729-49348386925`, updated 2026-12-14 23:01:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 39,298 events, 5,974 book snapshots, 69 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 9,699 | 0 | 23:00:36 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,568 | 2 | 22:59:51 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,656 | 0 | 23:01:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,212 | 2 | 23:00:56 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,330 | 0 | 23:00:21 |
| Anthropic announces its own chip before 2028? | $100 | 4,791 | 0 | 23:00:54 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,769 | 60 | 23:00:46 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,924 | 2 | 22:59:06 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,349 | 3 | 23:00:39 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
