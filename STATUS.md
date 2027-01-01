# Recorder status

Shift `20270101T1341-53146489494`, updated 2027-01-01 18:27:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 47,364 events, 5,136 book snapshots, 10 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,476 | 2 | 18:27:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,137 | 0 | 18:26:17 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,946 | 0 | 18:27:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 966 | 0 | 18:27:27 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,816 | 0 | 18:27:38 |
| Anthropic announces its own chip before 2028? | $100 | 17,181 | 2 | 18:27:32 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,123 | 0 | 18:27:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,459 | 6 | 18:27:40 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,260 | 0 | 18:27:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
