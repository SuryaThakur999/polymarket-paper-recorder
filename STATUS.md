# Recorder status

Shift `20261219T1907-50527708360`, updated 2026-12-19 21:23:18 UTC. Paper only, public data, no keys, no orders.

This shift so far: 31,256 events, 2,468 book snapshots, 24 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,384 | 0 | 21:23:11 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,310 | 0 | 21:23:03 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,607 | 0 | 21:23:13 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,725 | 0 | 21:23:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,277 | 0 | 21:23:16 |
| Anthropic announces its own chip before 2028? | $100 | 2,395 | 0 | 21:23:13 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,149 | 0 | 21:23:17 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,988 | 0 | 21:22:22 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,421 | 24 | 21:23:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
