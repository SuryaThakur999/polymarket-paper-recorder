# Recorder status

Shift `20261221T0454-50731252972`, updated 2026-12-21 08:55:17 UTC. Paper only, public data, no keys, no orders.

This shift so far: 73,278 events, 4,430 book snapshots, 71 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 13,329 | 2 | 08:55:16 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 17,287 | 0 | 08:55:16 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,043 | 0 | 08:55:12 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,481 | 0 | 08:54:38 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,034 | 0 | 08:54:40 |
| Anthropic announces its own chip before 2028? | $100 | 5,864 | 67 | 08:55:14 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 14,667 | 0 | 08:55:10 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,722 | 0 | 08:54:38 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,851 | 2 | 08:54:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
