# Recorder status

Shift `20261210T2240-48664799988`, updated 2026-12-11 01:11:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 17,051 events, 2,798 book snapshots, 12 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 293 | 0 | 01:09:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,670 | 0 | 01:10:17 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,472 | 0 | 01:11:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,662 | 1 | 01:08:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,259 | 0 | 01:11:06 |
| Anthropic announces its own chip before 2028? | $100 | 1,463 | 0 | 01:11:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,823 | 5 | 01:11:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,791 | 2 | 01:10:43 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,618 | 4 | 01:10:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
