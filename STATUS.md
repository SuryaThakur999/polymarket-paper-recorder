# Recorder status

Shift `20261214T1729-49348386925`, updated 2026-12-14 22:15:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 34,357 events, 5,176 book snapshots, 62 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,372 | 0 | 22:15:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,424 | 2 | 22:15:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,276 | 0 | 22:15:45 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,031 | 0 | 22:15:06 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,113 | 0 | 22:15:21 |
| Anthropic announces its own chip before 2028? | $100 | 4,252 | 0 | 22:15:45 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,595 | 55 | 22:15:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,599 | 2 | 22:10:46 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,695 | 3 | 22:15:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
