# Recorder status

Shift `20261227T1229-52108583638`, updated 2026-12-27 16:00:40 UTC. Paper only, public data, no keys, no orders.

This shift so far: 66,974 events, 3,828 book snapshots, 32 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 9,603 | 0 | 16:00:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,718 | 0 | 15:59:41 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 16,710 | 0 | 16:00:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,777 | 0 | 15:59:47 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 707 | 0 | 16:00:14 |
| Anthropic announces its own chip before 2028? | $100 | 20,146 | 18 | 16:00:39 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,086 | 0 | 16:00:36 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,308 | 14 | 16:00:39 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,919 | 0 | 16:00:39 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
