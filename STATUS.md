# Recorder status

Shift `20270101T1341-53146489494`, updated 2027-01-01 17:27:33 UTC. Paper only, public data, no keys, no orders.

This shift so far: 38,672 events, 4,072 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,120 | 2 | 17:27:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,542 | 0 | 17:27:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,182 | 0 | 17:23:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 774 | 0 | 17:27:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,117 | 0 | 17:27:09 |
| Anthropic announces its own chip before 2028? | $100 | 15,782 | 0 | 17:27:22 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,568 | 0 | 17:27:30 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 602 | 6 | 17:27:28 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,985 | 0 | 17:27:29 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
