# Recorder status

Shift `20261230T2125-52843134715`, updated 2026-12-31 03:12:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 58,891 events, 6,246 book snapshots, 45 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,988 | 4 | 03:12:05 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,035 | 5 | 03:11:52 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,745 | 2 | 03:11:59 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,815 | 0 | 03:11:50 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,576 | 0 | 03:11:44 |
| Anthropic announces its own chip before 2028? | $100 | 22,742 | 2 | 03:12:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,834 | 0 | 03:12:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,878 | 0 | 03:12:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,278 | 32 | 03:12:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
