# Recorder status

Shift `20270101T1341-53146489494`, updated 2027-01-01 17:57:39 UTC. Paper only, public data, no keys, no orders.

This shift so far: 43,160 events, 4,596 book snapshots, 10 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,308 | 2 | 17:56:47 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,839 | 0 | 17:56:45 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,285 | 0 | 17:55:44 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 846 | 0 | 17:57:24 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,503 | 0 | 17:57:33 |
| Anthropic announces its own chip before 2028? | $100 | 16,689 | 2 | 17:57:23 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,409 | 0 | 17:57:37 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,015 | 6 | 17:56:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,266 | 0 | 17:57:34 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
