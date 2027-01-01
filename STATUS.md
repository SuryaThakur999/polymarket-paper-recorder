# Recorder status

Shift `20270101T0722-53106303897`, updated 2027-01-01 10:38:20 UTC. Paper only, public data, no keys, no orders.

This shift so far: 27,009 events, 3,560 book snapshots, 42 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,503 | 0 | 10:38:02 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,180 | 0 | 10:38:17 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,068 | 0 | 10:37:46 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 651 | 0 | 10:37:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,420 | 0 | 10:38:08 |
| Anthropic announces its own chip before 2028? | $100 | 8,930 | 4 | 10:38:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,395 | 17 | 10:38:13 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,238 | 17 | 10:37:20 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,624 | 4 | 10:38:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
