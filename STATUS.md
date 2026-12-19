# Recorder status

Shift `20261219T1907-50527708360`, updated 2026-12-19 23:08:34 UTC. Paper only, public data, no keys, no orders.

This shift so far: 54,456 events, 4,360 book snapshots, 26 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 12,447 | 0 | 23:08:13 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,158 | 0 | 23:08:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,173 | 0 | 23:08:20 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,486 | 0 | 23:07:39 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,142 | 0 | 23:08:13 |
| Anthropic announces its own chip before 2028? | $100 | 4,610 | 0 | 23:08:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,581 | 0 | 23:08:31 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,017 | 0 | 23:08:27 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,842 | 26 | 23:08:30 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
