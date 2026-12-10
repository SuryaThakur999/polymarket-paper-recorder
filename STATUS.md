# Recorder status

Shift `20261210T1735-48606084869`, updated 2026-12-10 21:21:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 19,100 events, 4,060 book snapshots, 19 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 697 | 0 | 21:19:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 159 | 8 | 21:15:52 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,323 | 8 | 21:21:41 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,593 | 0 | 21:21:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,651 | 0 | 21:21:28 |
| Anthropic announces its own chip before 2028? | $100 | 2,728 | 0 | 21:21:44 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,212 | 3 | 21:21:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,390 | 0 | 21:21:39 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,347 | 0 | 21:21:37 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
