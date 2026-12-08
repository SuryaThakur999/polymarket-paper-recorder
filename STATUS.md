# Recorder status

Shift `20261208T0424-47986338655`, updated 2026-12-08 09:10:40 UTC. Paper only, public data, no keys, no orders.

This shift so far: 21,930 events, 5,150 book snapshots, 41 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 801 | 5 | 09:02:32 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 418 | 0 | 08:27:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 363 | 0 | 09:10:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,748 | 2 | 09:10:19 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,458 | 0 | 09:10:30 |
| Anthropic announces its own chip before 2028? | $100 | 2,500 | 2 | 09:10:16 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,213 | 10 | 09:10:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,139 | 0 | 09:10:16 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,290 | 22 | 09:10:39 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
