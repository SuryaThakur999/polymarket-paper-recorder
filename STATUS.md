# Recorder status

Shift `20270101T1952-53190711737`, updated 2027-01-01 21:38:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 13,762 events, 1,912 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 989 | 0 | 21:37:59 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,763 | 0 | 21:38:02 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 292 | 0 | 21:36:02 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 779 | 0 | 21:37:53 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,119 | 0 | 21:37:48 |
| Anthropic announces its own chip before 2028? | $100 | 2,389 | 0 | 21:38:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,505 | 0 | 21:37:57 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 996 | 0 | 21:36:52 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,930 | 4 | 21:38:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
