# Recorder status

Shift `20270101T1327-53144932673`, updated 2027-01-01 17:43:40 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,514 events, 4,578 book snapshots, 10 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,402 | 2 | 17:43:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,856 | 0 | 17:43:24 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,261 | 0 | 17:41:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 868 | 0 | 17:43:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,425 | 0 | 17:43:36 |
| Anthropic announces its own chip before 2028? | $100 | 16,643 | 2 | 17:43:40 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,187 | 0 | 17:43:37 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 831 | 6 | 17:43:34 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,041 | 0 | 17:43:31 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
