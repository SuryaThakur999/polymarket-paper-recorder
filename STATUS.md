# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 02:41:17 UTC. Paper only, public data, no keys, no orders.

This shift so far: 14,120 events, 1,368 book snapshots, 3 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,548 | 0 | 02:40:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 711 | 0 | 02:36:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,954 | 0 | 02:41:16 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 946 | 0 | 02:41:16 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 690 | 0 | 02:41:15 |
| Anthropic announces its own chip before 2028? | $100 | 3,938 | 0 | 02:41:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,776 | 0 | 02:41:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 466 | 0 | 02:41:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,091 | 3 | 02:41:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
