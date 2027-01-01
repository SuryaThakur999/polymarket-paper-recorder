# Recorder status

Shift `20270101T1327-53144932673`, updated 2027-01-01 14:58:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 13,806 events, 1,640 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,083 | 2 | 14:57:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 279 | 0 | 14:55:19 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 591 | 0 | 14:57:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 318 | 0 | 14:58:10 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 707 | 0 | 14:58:01 |
| Anthropic announces its own chip before 2028? | $100 | 5,560 | 0 | 14:58:13 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,466 | 0 | 14:58:12 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 214 | 0 | 14:57:33 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,588 | 0 | 14:57:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
