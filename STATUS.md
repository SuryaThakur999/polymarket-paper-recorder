# Recorder status

Shift `20270101T1327-53144937517`, updated 2027-01-01 18:13:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 46,319 events, 5,118 book snapshots, 10 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,560 | 2 | 18:13:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,971 | 0 | 18:10:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,624 | 0 | 18:13:33 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 981 | 0 | 18:13:37 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,790 | 0 | 18:13:30 |
| Anthropic announces its own chip before 2028? | $100 | 17,317 | 2 | 18:13:28 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,924 | 0 | 18:13:37 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,242 | 6 | 18:13:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,910 | 0 | 18:13:03 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
