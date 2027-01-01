# Recorder status

Shift `20270101T1952-53190711737`, updated 2027-01-01 21:53:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 15,976 events, 2,184 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,265 | 0 | 21:52:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,187 | 0 | 21:52:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 537 | 0 | 21:53:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 860 | 0 | 21:53:03 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,273 | 0 | 21:52:43 |
| Anthropic announces its own chip before 2028? | $100 | 2,573 | 0 | 21:53:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,882 | 0 | 21:52:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,127 | 0 | 21:52:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,272 | 6 | 21:53:04 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
