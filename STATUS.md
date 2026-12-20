# Recorder status

Shift `20261220T0410-50579309428`, updated 2026-12-20 05:55:56 UTC. Paper only, public data, no keys, no orders.

This shift so far: 28,342 events, 1,912 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,336 | 0 | 05:55:56 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,640 | 0 | 05:55:38 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,524 | 4 | 05:55:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,385 | 0 | 05:55:56 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,558 | 0 | 05:55:33 |
| Anthropic announces its own chip before 2028? | $100 | 2,313 | 0 | 05:55:18 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,452 | 0 | 05:55:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,777 | 0 | 05:55:56 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,357 | 1 | 05:55:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
