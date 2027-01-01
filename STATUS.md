# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 06:11:50 UTC. Paper only, public data, no keys, no orders.

This shift so far: 50,122 events, 5,120 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,697 | 0 | 06:11:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,131 | 0 | 05:53:40 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,863 | 2 | 06:10:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,409 | 0 | 06:11:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,606 | 0 | 06:11:19 |
| Anthropic announces its own chip before 2028? | $100 | 12,773 | 0 | 06:11:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,546 | 6 | 06:11:12 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,245 | 0 | 06:07:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,852 | 3 | 06:11:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
