# Recorder status

Shift `20270101T1327-53144932673`, updated 2027-01-01 14:13:08 UTC. Paper only, public data, no keys, no orders.

This shift so far: 6,381 events, 830 book snapshots, 1 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 619 | 1 | 14:12:49 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 215 | 0 | 14:11:58 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 283 | 0 | 14:13:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 134 | 0 | 14:12:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 359 | 0 | 14:11:26 |
| Anthropic announces its own chip before 2028? | $100 | 2,570 | 0 | 14:13:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 620 | 0 | 14:12:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 111 | 0 | 14:12:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,470 | 0 | 14:13:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
