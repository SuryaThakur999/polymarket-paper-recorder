# Recorder status

Shift `20261208T2145-48168778642`, updated 2026-12-08 23:46:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 9,297 events, 2,190 book snapshots, 27 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 152 | 0 | 23:45:56 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 454 | 0 | 23:46:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 841 | 10 | 23:45:48 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 876 | 4 | 23:45:44 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,894 | 5 | 23:45:31 |
| Anthropic announces its own chip before 2028? | $100 | 1,966 | 0 | 23:45:48 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 720 | 0 | 23:45:48 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 777 | 6 | 23:45:57 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,617 | 2 | 23:45:43 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
