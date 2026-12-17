# Recorder status

Shift `20261217T0059-49946377667`, updated 2026-12-17 05:30:18 UTC. Paper only, public data, no keys, no orders.

This shift so far: 47,178 events, 4,882 book snapshots, 50 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,383 | 0 | 05:30:02 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,860 | 0 | 05:30:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,738 | 15 | 05:29:44 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,166 | 0 | 05:29:42 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,108 | 0 | 05:29:40 |
| Anthropic announces its own chip before 2028? | $100 | 4,414 | 0 | 05:30:12 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,770 | 33 | 05:30:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,424 | 0 | 05:30:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,315 | 2 | 05:30:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
