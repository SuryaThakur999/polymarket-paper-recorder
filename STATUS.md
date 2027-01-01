# Recorder status

Shift `20270101T1951-53190705683`, updated 2027-01-01 21:37:47 UTC. Paper only, public data, no keys, no orders.

This shift so far: 13,742 events, 1,912 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 964 | 0 | 21:37:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,759 | 0 | 21:37:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 292 | 0 | 21:36:02 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 778 | 0 | 21:37:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,129 | 0 | 21:37:31 |
| Anthropic announces its own chip before 2028? | $100 | 2,393 | 0 | 21:37:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,518 | 0 | 21:37:45 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 997 | 0 | 21:36:52 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,912 | 4 | 21:37:32 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
