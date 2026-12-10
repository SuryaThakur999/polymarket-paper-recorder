# Recorder status

Shift `20261210T0929-48515022146`, updated 2026-12-10 13:45:15 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,028 events, 4,694 book snapshots, 69 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 605 | 0 | 13:44:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 441 | 0 | 13:40:51 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,930 | 30 | 13:44:34 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 11,455 | 3 | 13:45:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,698 | 0 | 13:45:09 |
| Anthropic announces its own chip before 2028? | $100 | 3,032 | 0 | 13:45:15 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,066 | 28 | 13:45:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,268 | 0 | 13:36:19 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,533 | 8 | 13:44:24 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
