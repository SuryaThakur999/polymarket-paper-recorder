# Recorder status

Shift `20270101T0722-53106303897`, updated 2027-01-01 07:37:52 UTC. Paper only, public data, no keys, no orders.

This shift so far: 1,398 events, 290 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 165 | 0 | 07:37:16 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2 | 0 | 07:22:53 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 62 | 0 | 07:36:52 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 36 | 0 | 07:37:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 56 | 0 | 07:37:49 |
| Anthropic announces its own chip before 2028? | $100 | 549 | 0 | 07:37:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 279 | 3 | 07:37:41 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 9 | 0 | 07:37:06 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 240 | 4 | 07:37:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
