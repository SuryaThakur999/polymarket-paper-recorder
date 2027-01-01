# Recorder status

Shift `20261231T2356-53058625598`, updated 2027-01-01 04:13:23 UTC. Paper only, public data, no keys, no orders.

This shift so far: 49,270 events, 4,596 book snapshots, 44 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,283 | 0 | 04:12:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,832 | 0 | 04:13:04 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,333 | 2 | 04:13:18 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,704 | 0 | 04:13:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,971 | 0 | 04:07:13 |
| Anthropic announces its own chip before 2028? | $100 | 10,936 | 0 | 04:13:21 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,503 | 2 | 04:12:52 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,398 | 0 | 04:10:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,310 | 40 | 04:12:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
