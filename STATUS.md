# Recorder status

Shift `20270101T1951-53190705683`, updated 2027-01-01 20:52:39 UTC. Paper only, public data, no keys, no orders.

This shift so far: 8,092 events, 1,102 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 493 | 0 | 20:52:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 948 | 0 | 20:52:11 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 180 | 0 | 20:51:20 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 444 | 0 | 20:52:26 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 639 | 0 | 20:52:00 |
| Anthropic announces its own chip before 2028? | $100 | 1,639 | 0 | 20:52:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,390 | 0 | 20:52:35 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 621 | 0 | 20:52:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,738 | 4 | 20:52:39 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
