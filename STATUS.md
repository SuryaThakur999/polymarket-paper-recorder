# Recorder status

Shift `20270101T0722-53106309445`, updated 2027-01-01 08:38:15 UTC. Paper only, public data, no keys, no orders.

This shift so far: 10,301 events, 1,400 book snapshots, 42 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,798 | 0 | 08:37:54 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 232 | 0 | 08:38:08 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 447 | 0 | 08:37:35 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 257 | 0 | 08:37:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 448 | 0 | 08:38:06 |
| Anthropic announces its own chip before 2028? | $100 | 3,383 | 4 | 08:38:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,388 | 17 | 08:38:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 365 | 17 | 08:37:55 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 983 | 4 | 08:38:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
