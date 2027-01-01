# Recorder status

Shift `20270101T0722-53106309445`, updated 2027-01-01 10:08:29 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,040 events, 3,020 book snapshots, 42 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,026 | 0 | 10:07:51 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 648 | 0 | 10:07:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 722 | 0 | 10:08:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 542 | 0 | 10:08:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,175 | 0 | 10:07:39 |
| Anthropic announces its own chip before 2028? | $100 | 7,845 | 4 | 10:08:28 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,143 | 17 | 10:08:19 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,135 | 17 | 10:08:25 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,804 | 4 | 10:08:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
