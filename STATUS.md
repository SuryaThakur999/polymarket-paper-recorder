# Recorder status

Shift `20270101T1327-53144932673`, updated 2027-01-01 18:43:49 UTC. Paper only, public data, no keys, no orders.

This shift so far: 50,954 events, 5,644 book snapshots, 14 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,738 | 2 | 18:43:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,325 | 0 | 18:43:20 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,130 | 0 | 18:42:36 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,101 | 0 | 18:43:46 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,122 | 0 | 18:42:57 |
| Anthropic announces its own chip before 2028? | $100 | 17,998 | 4 | 18:43:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,930 | 0 | 18:43:38 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,595 | 8 | 18:43:48 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,016 | 0 | 18:43:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
