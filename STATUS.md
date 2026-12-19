# Recorder status

Shift `20261219T0451-50445568735`, updated 2026-12-19 10:37:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 103,692 events, 6,268 book snapshots, 4 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 15,014 | 0 | 10:36:59 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 17,299 | 0 | 10:36:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 29,385 | 0 | 10:36:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,252 | 2 | 10:36:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,018 | 0 | 10:36:40 |
| Anthropic announces its own chip before 2028? | $100 | 8,335 | 0 | 10:36:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,708 | 0 | 10:36:54 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,504 | 2 | 10:37:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,177 | 0 | 10:36:53 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
