# Recorder status

Shift `20270101T0722-53106309445`, updated 2027-01-01 09:08:20 UTC. Paper only, public data, no keys, no orders.

This shift so far: 13,950 events, 1,940 book snapshots, 42 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,221 | 0 | 09:08:03 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 490 | 0 | 09:00:57 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 555 | 0 | 09:08:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 338 | 0 | 09:07:57 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 662 | 0 | 09:07:26 |
| Anthropic announces its own chip before 2028? | $100 | 4,165 | 4 | 09:08:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,090 | 17 | 09:08:19 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 540 | 17 | 09:08:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,889 | 4 | 09:08:17 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
