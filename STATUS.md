# Recorder status

Shift `20270101T0722-53106303897`, updated 2027-01-01 08:22:58 UTC. Paper only, public data, no keys, no orders.

This shift so far: 7,702 events, 1,130 book snapshots, 42 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,305 | 0 | 08:22:57 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 21 | 0 | 08:21:17 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 405 | 0 | 08:22:54 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 165 | 0 | 08:22:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 276 | 0 | 08:22:50 |
| Anthropic announces its own chip before 2028? | $100 | 2,511 | 4 | 08:22:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,994 | 17 | 08:22:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 258 | 17 | 08:22:42 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 767 | 4 | 08:22:58 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
