# Recorder status

Shift `20261219T1027-50476225600`, updated 2026-12-19 14:28:27 UTC. Paper only, public data, no keys, no orders.

This shift so far: 56,936 events, 4,356 book snapshots, 34 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,512 | 2 | 14:28:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,140 | 2 | 14:27:13 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 16,333 | 10 | 14:28:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,364 | 2 | 14:27:44 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,994 | 0 | 14:27:35 |
| Anthropic announces its own chip before 2028? | $100 | 5,728 | 0 | 14:28:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,516 | 6 | 14:28:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,901 | 4 | 14:28:19 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,448 | 8 | 14:28:26 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
