# Recorder status

Shift `20270101T1327-53144932673`, updated 2027-01-01 19:13:15 UTC. Paper only, public data, no keys, no orders.

This shift so far: 54,033 events, 6,166 book snapshots, 14 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,899 | 2 | 19:12:51 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,508 | 0 | 19:13:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,253 | 0 | 19:13:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,244 | 0 | 19:12:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,439 | 0 | 19:12:40 |
| Anthropic announces its own chip before 2028? | $100 | 18,648 | 4 | 19:12:59 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,573 | 0 | 19:12:52 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,716 | 8 | 19:12:43 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,753 | 0 | 19:13:03 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
