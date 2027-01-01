# Recorder status

Shift `20270101T1327-53144932673`, updated 2027-01-01 15:28:19 UTC. Paper only, public data, no keys, no orders.

This shift so far: 18,432 events, 2,162 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,280 | 2 | 15:27:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 444 | 0 | 15:27:53 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 777 | 0 | 15:25:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 458 | 0 | 15:28:16 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 910 | 0 | 15:28:15 |
| Anthropic announces its own chip before 2028? | $100 | 7,273 | 0 | 15:28:16 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,068 | 0 | 15:28:07 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 302 | 0 | 15:27:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,920 | 0 | 15:28:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
