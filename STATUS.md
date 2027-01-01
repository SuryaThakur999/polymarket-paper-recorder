# Recorder status

Shift `20270101T0722-53106309445`, updated 2027-01-01 12:38:54 UTC. Paper only, public data, no keys, no orders.

This shift so far: 46,474 events, 5,718 book snapshots, 64 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,915 | 0 | 12:37:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,518 | 2 | 12:37:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,896 | 0 | 12:38:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,157 | 0 | 12:38:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,518 | 0 | 12:38:27 |
| Anthropic announces its own chip before 2028? | $100 | 15,458 | 7 | 12:38:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,382 | 17 | 12:38:44 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,593 | 17 | 12:38:31 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,037 | 21 | 12:38:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
