# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-01 23:14:17 UTC. Paper only, public data, no keys, no orders.

This shift so far: 15,485 events, 1,640 book snapshots, 3 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 943 | 0 | 23:12:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,091 | 0 | 23:10:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,184 | 0 | 23:14:12 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 413 | 0 | 23:14:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,021 | 0 | 23:13:26 |
| Anthropic announces its own chip before 2028? | $100 | 2,641 | 0 | 23:14:16 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,155 | 0 | 23:14:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,344 | 0 | 23:14:16 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,693 | 3 | 23:14:03 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
