# Recorder status

Shift `20261227T1229-52108583638`, updated 2026-12-27 17:00:52 UTC. Paper only, public data, no keys, no orders.

This shift so far: 83,420 events, 4,934 book snapshots, 88 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 12,424 | 0 | 17:00:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,973 | 0 | 17:00:49 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 21,081 | 0 | 17:00:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,070 | 7 | 17:00:10 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,140 | 0 | 17:00:45 |
| Anthropic announces its own chip before 2028? | $100 | 23,814 | 67 | 17:00:49 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,589 | 0 | 17:00:52 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,687 | 14 | 17:00:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,642 | 0 | 17:00:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
