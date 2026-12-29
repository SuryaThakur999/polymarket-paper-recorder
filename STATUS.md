# Recorder status

Shift `20261229T1327-52530541586`, updated 2026-12-29 17:28:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 51,607 events, 4,404 book snapshots, 16 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,914 | 12 | 17:28:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 566 | 0 | 17:27:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,327 | 1 | 17:28:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,257 | 0 | 17:28:12 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,036 | 0 | 17:28:44 |
| Anthropic announces its own chip before 2028? | $100 | 14,966 | 0 | 17:28:43 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,453 | 0 | 17:28:44 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 574 | 2 | 17:28:39 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,514 | 1 | 17:28:32 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
