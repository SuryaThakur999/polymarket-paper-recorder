# Recorder status

Shift `20270101T0722-53106303897`, updated 2027-01-01 11:23:28 UTC. Paper only, public data, no keys, no orders.

This shift so far: 35,196 events, 4,374 book snapshots, 47 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,276 | 0 | 11:23:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,302 | 2 | 11:22:34 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,469 | 0 | 11:23:14 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 854 | 0 | 11:23:27 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,854 | 0 | 11:23:28 |
| Anthropic announces its own chip before 2028? | $100 | 11,013 | 7 | 11:23:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,130 | 17 | 11:23:19 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,356 | 17 | 11:23:12 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,943 | 4 | 11:23:28 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
