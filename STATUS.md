# Recorder status

Shift `20270101T1327-53144932673`, updated 2027-01-01 15:43:21 UTC. Paper only, public data, no keys, no orders.

This shift so far: 21,001 events, 2,432 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,399 | 2 | 15:42:55 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 640 | 0 | 15:43:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 820 | 0 | 15:41:59 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 514 | 0 | 15:42:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,082 | 0 | 15:43:11 |
| Anthropic announces its own chip before 2028? | $100 | 8,437 | 0 | 15:43:21 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,356 | 0 | 15:43:16 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 314 | 0 | 15:42:46 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,439 | 0 | 15:43:13 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
