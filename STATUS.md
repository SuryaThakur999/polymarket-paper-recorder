# Recorder status

Shift `20261220T0410-50579304690`, updated 2026-12-20 09:41:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 91,114 events, 5,950 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 12,840 | 0 | 09:41:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,647 | 0 | 09:41:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 19,938 | 4 | 09:41:36 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 9,485 | 0 | 09:41:37 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,067 | 0 | 09:41:35 |
| Anthropic announces its own chip before 2028? | $100 | 7,099 | 4 | 09:41:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,435 | 0 | 09:41:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,561 | 2 | 09:41:36 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,042 | 1 | 09:41:28 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
