# Recorder status

Shift `20261231T0625-52915599238`, updated 2026-12-31 08:11:34 UTC. Paper only, public data, no keys, no orders.

This shift so far: 21,185 events, 1,912 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,865 | 0 | 08:11:31 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,021 | 0 | 08:08:44 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,428 | 0 | 08:11:30 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,104 | 0 | 08:11:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 903 | 0 | 08:11:34 |
| Anthropic announces its own chip before 2028? | $100 | 5,557 | 0 | 08:11:33 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,334 | 0 | 08:11:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 456 | 0 | 08:11:25 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,517 | 7 | 08:11:28 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
