# Recorder status

Shift `20261213T0558-49074280997`, updated 2026-12-13 11:14:56 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,834 events, 5,728 book snapshots, 50 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,735 | 0 | 11:14:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,319 | 20 | 11:14:29 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,808 | 12 | 11:14:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,968 | 0 | 10:34:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 9,889 | 0 | 11:14:42 |
| Anthropic announces its own chip before 2028? | $100 | 6,675 | 11 | 11:14:54 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,563 | 3 | 11:14:45 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,812 | 0 | 11:14:39 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,065 | 4 | 11:14:38 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
