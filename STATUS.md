# Recorder status

Shift `20261219T1027-50476225600`, updated 2026-12-19 10:42:49 UTC. Paper only, public data, no keys, no orders.

This shift so far: 4,225 events, 298 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 532 | 0 | 10:42:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 563 | 2 | 10:42:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,144 | 0 | 10:42:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 75 | 0 | 10:42:18 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 191 | 0 | 10:42:13 |
| Anthropic announces its own chip before 2028? | $100 | 478 | 0 | 10:42:45 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 382 | 3 | 10:42:45 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 376 | 2 | 10:42:46 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 484 | 0 | 10:42:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
