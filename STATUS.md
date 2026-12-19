# Recorder status

Shift `20261219T1027-50476225600`, updated 2026-12-19 15:13:34 UTC. Paper only, public data, no keys, no orders.

This shift so far: 65,572 events, 5,166 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 10,000 | 2 | 15:13:33 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,948 | 2 | 15:13:14 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,324 | 16 | 15:11:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,492 | 2 | 15:12:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,307 | 0 | 15:13:30 |
| Anthropic announces its own chip before 2028? | $100 | 6,727 | 0 | 15:13:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,343 | 6 | 15:13:31 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,270 | 4 | 15:13:21 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,162 | 8 | 15:13:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
