# Recorder status

Shift `20261212T0815-48951198577`, updated 2026-12-12 12:30:59 UTC. Paper only, public data, no keys, no orders.

This shift so far: 35,100 events, 4,594 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,163 | 0 | 12:30:58 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,299 | 4 | 12:30:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,020 | 0 | 12:30:47 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,467 | 0 | 12:30:51 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,100 | 0 | 12:30:44 |
| Anthropic announces its own chip before 2028? | $100 | 3,544 | 0 | 12:30:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,668 | 0 | 12:30:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,424 | 0 | 12:30:53 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,415 | 0 | 12:30:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
