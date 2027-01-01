# Recorder status

Shift `20270101T1327-53144932673`, updated 2027-01-01 15:13:17 UTC. Paper only, public data, no keys, no orders.

This shift so far: 15,863 events, 1,892 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,180 | 2 | 15:12:18 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 292 | 0 | 15:11:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 692 | 0 | 15:12:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 385 | 0 | 15:12:54 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 764 | 0 | 15:12:59 |
| Anthropic announces its own chip before 2028? | $100 | 6,381 | 0 | 15:13:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,809 | 0 | 15:12:52 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 260 | 0 | 15:13:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,100 | 0 | 15:13:12 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
