# Recorder status

Shift `20261219T1907-50527708360`, updated 2026-12-19 22:08:25 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,655 events, 3,280 book snapshots, 26 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,762 | 0 | 22:08:18 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,905 | 0 | 22:07:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,270 | 0 | 22:08:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,762 | 0 | 22:08:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,678 | 0 | 22:08:20 |
| Anthropic announces its own chip before 2028? | $100 | 3,440 | 0 | 22:08:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,689 | 0 | 22:08:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,143 | 0 | 22:08:19 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,006 | 26 | 22:08:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
