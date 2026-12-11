# Recorder status

Shift `20261210T2240-48664799988`, updated 2026-12-11 04:11:34 UTC. Paper only, public data, no keys, no orders.

This shift so far: 34,298 events, 6,026 book snapshots, 18 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,588 | 2 | 04:10:29 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,250 | 0 | 04:08:52 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,083 | 0 | 04:11:30 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,936 | 1 | 04:11:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,611 | 0 | 04:10:36 |
| Anthropic announces its own chip before 2028? | $100 | 3,748 | 0 | 04:11:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,579 | 5 | 04:11:31 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,529 | 6 | 04:11:31 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,974 | 4 | 04:11:12 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
