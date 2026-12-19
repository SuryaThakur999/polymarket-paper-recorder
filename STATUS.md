# Recorder status

Shift `20261219T1907-50527708360`, updated 2026-12-19 23:23:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 56,800 events, 4,630 book snapshots, 26 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 13,149 | 0 | 23:23:36 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,283 | 0 | 23:23:21 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,476 | 0 | 23:23:31 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,631 | 0 | 23:23:37 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,244 | 0 | 23:22:58 |
| Anthropic announces its own chip before 2028? | $100 | 4,848 | 0 | 23:23:13 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,800 | 0 | 23:23:23 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,235 | 0 | 23:23:24 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,134 | 26 | 23:23:36 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
