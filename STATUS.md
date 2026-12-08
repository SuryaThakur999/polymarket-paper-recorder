# Recorder status

Shift `20261208T0633-48003223451`, updated 2026-12-08 11:04:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 22,100 events, 4,936 book snapshots, 44 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 695 | 4 | 11:03:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 174 | 0 | 11:03:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 498 | 0 | 11:03:41 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,380 | 0 | 11:04:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,190 | 0 | 11:03:57 |
| Anthropic announces its own chip before 2028? | $100 | 2,167 | 2 | 11:04:33 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,435 | 11 | 11:04:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,694 | 8 | 11:03:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,867 | 19 | 11:03:37 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
