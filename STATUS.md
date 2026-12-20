# Recorder status

Shift `20261219T1907-50527708360`, updated 2026-12-20 00:23:46 UTC. Paper only, public data, no keys, no orders.

This shift so far: 67,966 events, 5,712 book snapshots, 28 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 15,405 | 0 | 00:23:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,184 | 0 | 00:21:54 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,146 | 0 | 00:23:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,172 | 0 | 00:23:39 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,680 | 0 | 00:23:40 |
| Anthropic announces its own chip before 2028? | $100 | 6,081 | 2 | 00:23:30 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,723 | 0 | 00:23:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,290 | 0 | 00:23:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,285 | 26 | 00:23:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
