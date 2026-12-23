# Recorder status

Shift `20261223T1115-51318418396`, updated 2026-12-23 13:31:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,647 events, 2,490 book snapshots, 6 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,393 | 0 | 13:29:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,812 | 0 | 13:30:57 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,731 | 0 | 13:31:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,468 | 0 | 13:30:16 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,945 | 0 | 13:31:01 |
| Anthropic announces its own chip before 2028? | $100 | 2,820 | 0 | 13:31:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,441 | 0 | 13:30:43 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 93 | 0 | 13:19:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,944 | 6 | 13:30:26 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
