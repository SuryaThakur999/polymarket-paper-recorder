# Recorder status

Shift `20261208T0424-47986338655`, updated 2026-12-08 09:25:42 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,255 events, 5,456 book snapshots, 43 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 805 | 5 | 09:23:35 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 423 | 0 | 09:24:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 382 | 0 | 09:23:35 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,872 | 2 | 09:25:37 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,723 | 0 | 09:25:37 |
| Anthropic announces its own chip before 2028? | $100 | 2,593 | 2 | 09:24:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,293 | 10 | 09:24:56 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,353 | 0 | 09:25:24 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,812 | 24 | 09:25:43 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
