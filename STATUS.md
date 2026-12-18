# Recorder status

Shift `20261218T1615-50335849331`, updated 2026-12-18 22:01:25 UTC. Paper only, public data, no keys, no orders.

This shift so far: 93,266 events, 6,216 book snapshots, 35 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 18,542 | 12 | 22:01:09 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 8,731 | 0 | 22:01:18 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,887 | 0 | 22:01:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,663 | 0 | 22:01:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,702 | 0 | 22:00:56 |
| Anthropic announces its own chip before 2028? | $100 | 4,907 | 0 | 22:01:14 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 17,151 | 18 | 22:01:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,113 | 0 | 22:01:19 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,570 | 5 | 22:01:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
