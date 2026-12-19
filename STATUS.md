# Recorder status

Shift `20261219T1027-50476229926`, updated 2026-12-19 15:13:51 UTC. Paper only, public data, no keys, no orders.

This shift so far: 65,637 events, 5,166 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 10,046 | 2 | 15:13:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,947 | 2 | 15:13:14 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,337 | 16 | 15:13:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,494 | 2 | 15:13:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,307 | 0 | 15:13:31 |
| Anthropic announces its own chip before 2028? | $100 | 6,714 | 0 | 15:13:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,338 | 6 | 15:13:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,298 | 4 | 15:13:50 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,156 | 8 | 15:13:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
