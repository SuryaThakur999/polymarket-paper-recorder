# Recorder status

Shift `20261230T0002-52642031424`, updated 2026-12-30 05:04:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 46,217 events, 5,408 book snapshots, 39 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,163 | 0 | 05:03:56 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 456 | 0 | 05:03:29 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,899 | 1 | 05:03:49 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,524 | 0 | 05:03:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 560 | 0 | 04:57:44 |
| Anthropic announces its own chip before 2028? | $100 | 16,357 | 0 | 05:03:56 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,323 | 2 | 05:04:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,268 | 0 | 05:03:54 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,667 | 36 | 05:04:03 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
