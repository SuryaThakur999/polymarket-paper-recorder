# Recorder status

Shift `20261212T0815-48951198577`, updated 2026-12-12 13:31:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,938 events, 5,658 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,565 | 0 | 13:31:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,691 | 4 | 13:28:08 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 15,955 | 0 | 13:31:05 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,899 | 0 | 13:31:05 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,045 | 0 | 13:30:30 |
| Anthropic announces its own chip before 2028? | $100 | 4,327 | 0 | 13:31:06 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,196 | 0 | 13:31:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,592 | 2 | 13:30:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,668 | 0 | 13:30:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
