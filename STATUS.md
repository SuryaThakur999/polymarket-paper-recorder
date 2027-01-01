# Recorder status

Shift `20270101T1952-53190711737`, updated 2027-01-01 22:08:08 UTC. Paper only, public data, no keys, no orders.

This shift so far: 18,459 events, 2,454 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,551 | 0 | 22:07:44 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,517 | 0 | 22:08:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 660 | 0 | 22:07:44 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 926 | 0 | 22:07:22 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,454 | 0 | 22:07:19 |
| Anthropic announces its own chip before 2028? | $100 | 2,954 | 0 | 22:08:05 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,347 | 0 | 22:08:07 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,317 | 0 | 22:07:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,733 | 7 | 22:08:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
