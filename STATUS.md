# Recorder status

Shift `20270101T1952-53190711737`, updated 2027-01-01 23:23:19 UTC. Paper only, public data, no keys, no orders.

This shift so far: 32,022 events, 3,804 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,091 | 0 | 23:20:47 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,980 | 0 | 23:17:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,270 | 0 | 23:23:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,373 | 0 | 23:23:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,244 | 0 | 23:22:41 |
| Anthropic announces its own chip before 2028? | $100 | 5,376 | 0 | 23:23:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,079 | 0 | 23:23:16 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,598 | 0 | 23:22:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,011 | 7 | 23:23:14 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
