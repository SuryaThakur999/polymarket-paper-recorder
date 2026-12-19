# Recorder status

Shift `20261219T1027-50476225600`, updated 2026-12-19 11:27:56 UTC. Paper only, public data, no keys, no orders.

This shift so far: 15,637 events, 1,114 book snapshots, 16 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,111 | 2 | 11:27:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,529 | 2 | 11:27:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,246 | 0 | 11:27:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 403 | 2 | 11:27:53 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 779 | 0 | 11:25:29 |
| Anthropic announces its own chip before 2028? | $100 | 1,925 | 0 | 11:27:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,108 | 6 | 11:27:43 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,766 | 4 | 11:27:53 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,770 | 0 | 11:27:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
