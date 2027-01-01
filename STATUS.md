# Recorder status

Shift `20270101T1327-53144937517`, updated 2027-01-01 16:43:21 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,720 events, 3,512 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,941 | 2 | 16:42:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,344 | 0 | 16:41:14 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,065 | 0 | 16:43:21 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 672 | 0 | 16:42:57 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,738 | 0 | 16:43:09 |
| Anthropic announces its own chip before 2028? | $100 | 13,110 | 0 | 16:43:21 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,860 | 0 | 16:43:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 423 | 0 | 16:38:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,568 | 0 | 16:43:17 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
