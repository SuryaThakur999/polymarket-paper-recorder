# Recorder status

Shift `20261214T0714-49233416760`, updated 2026-12-14 12:30:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 26,339 events, 5,768 book snapshots, 16 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,318 | 0 | 12:29:31 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,262 | 14 | 12:29:15 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,839 | 0 | 12:29:52 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,327 | 0 | 12:29:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,791 | 0 | 12:29:22 |
| Anthropic announces its own chip before 2028? | $100 | 4,070 | 2 | 12:29:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,363 | 0 | 12:29:31 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,125 | 0 | 12:26:20 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,244 | 0 | 12:29:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
