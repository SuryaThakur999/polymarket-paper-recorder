# Recorder status

Shift `20270101T1327-53144932673`, updated 2027-01-01 16:13:26 UTC. Paper only, public data, no keys, no orders.

This shift so far: 25,380 events, 2,972 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,660 | 2 | 16:13:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 792 | 0 | 16:11:44 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 933 | 0 | 16:12:51 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 600 | 0 | 16:13:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,405 | 0 | 16:13:23 |
| Anthropic announces its own chip before 2028? | $100 | 10,704 | 0 | 16:13:23 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,958 | 0 | 16:12:48 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 365 | 0 | 16:12:48 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,963 | 0 | 16:13:17 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
