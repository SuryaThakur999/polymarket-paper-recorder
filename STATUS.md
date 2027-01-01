# Recorder status

Shift `20270101T1951-53190705683`, updated 2027-01-01 22:53:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 25,827 events, 3,264 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,861 | 0 | 22:52:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,856 | 0 | 22:52:15 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,148 | 0 | 22:52:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,037 | 0 | 22:52:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,001 | 0 | 22:52:59 |
| Anthropic announces its own chip before 2028? | $100 | 4,395 | 0 | 22:53:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,367 | 0 | 22:52:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,840 | 0 | 22:52:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,322 | 7 | 22:52:58 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
