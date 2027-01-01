# Recorder status

Shift `20270101T0722-53106309445`, updated 2027-01-01 07:38:06 UTC. Paper only, public data, no keys, no orders.

This shift so far: 1,403 events, 290 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 157 | 0 | 07:37:16 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2 | 0 | 07:23:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 59 | 0 | 07:36:52 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 34 | 0 | 07:37:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 56 | 0 | 07:37:49 |
| Anthropic announces its own chip before 2028? | $100 | 553 | 0 | 07:38:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 296 | 3 | 07:38:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 9 | 0 | 07:37:06 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 237 | 4 | 07:37:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
