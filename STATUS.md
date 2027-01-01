# Recorder status

Shift `20270101T1327-53144937517`, updated 2027-01-01 14:43:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 11,052 events, 1,370 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 938 | 2 | 14:42:14 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 255 | 0 | 14:40:16 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 454 | 0 | 14:40:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 235 | 0 | 14:42:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 587 | 0 | 14:42:51 |
| Anthropic announces its own chip before 2028? | $100 | 4,228 | 0 | 14:43:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,164 | 0 | 14:42:51 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 201 | 0 | 14:42:33 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,992 | 0 | 14:42:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
