# Recorder status

Shift `20261219T1027-50476229926`, updated 2026-12-19 14:13:39 UTC. Paper only, public data, no keys, no orders.

This shift so far: 53,500 events, 4,074 book snapshots, 24 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,928 | 2 | 14:13:16 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,906 | 2 | 14:12:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 15,423 | 0 | 14:13:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,306 | 2 | 14:13:39 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,910 | 0 | 14:13:06 |
| Anthropic announces its own chip before 2028? | $100 | 5,389 | 0 | 14:12:41 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,184 | 6 | 14:13:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,496 | 4 | 14:13:35 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,958 | 8 | 14:13:33 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
