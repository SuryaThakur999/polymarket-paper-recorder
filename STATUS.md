# Recorder status

Shift `20270101T1952-53190711737`, updated 2027-01-02 01:08:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 52,887 events, 5,700 book snapshots, 39 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,459 | 0 | 01:01:55 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,338 | 0 | 01:08:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,371 | 2 | 01:08:09 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,320 | 0 | 01:08:37 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,846 | 0 | 01:07:41 |
| Anthropic announces its own chip before 2028? | $100 | 9,390 | 0 | 01:08:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,112 | 30 | 01:08:36 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,199 | 0 | 01:08:28 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,852 | 7 | 01:08:26 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
