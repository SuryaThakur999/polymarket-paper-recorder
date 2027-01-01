# Recorder status

Shift `20270101T0722-53106303897`, updated 2027-01-01 08:07:56 UTC. Paper only, public data, no keys, no orders.

This shift so far: 5,092 events, 858 book snapshots, 31 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 982 | 0 | 08:07:56 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 12 | 0 | 08:00:49 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 243 | 0 | 08:07:52 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 118 | 0 | 08:07:10 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 194 | 0 | 08:07:43 |
| Anthropic announces its own chip before 2028? | $100 | 1,270 | 0 | 08:07:55 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,420 | 10 | 08:07:56 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 191 | 17 | 08:06:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 662 | 4 | 08:07:21 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
