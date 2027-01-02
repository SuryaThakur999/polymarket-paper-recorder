# Recorder status

Shift `20270101T1952-53190711737`, updated 2027-01-02 00:23:29 UTC. Paper only, public data, no keys, no orders.

This shift so far: 43,768 events, 4,868 book snapshots, 9 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,441 | 0 | 00:21:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,396 | 0 | 00:23:22 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,516 | 0 | 00:23:26 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,801 | 0 | 00:23:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,562 | 0 | 00:22:57 |
| Anthropic announces its own chip before 2028? | $100 | 7,464 | 0 | 00:23:26 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,016 | 2 | 00:23:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,770 | 0 | 00:23:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,802 | 7 | 00:23:17 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
