# Recorder status

Shift `20270101T1327-53144932673`, updated 2027-01-01 16:43:30 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,746 events, 3,494 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,941 | 2 | 16:42:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,344 | 0 | 16:43:26 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,068 | 0 | 16:43:25 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 672 | 0 | 16:42:57 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,739 | 0 | 16:43:26 |
| Anthropic announces its own chip before 2028? | $100 | 13,102 | 0 | 16:43:21 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,874 | 0 | 16:43:30 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 424 | 0 | 16:43:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,582 | 0 | 16:43:29 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
