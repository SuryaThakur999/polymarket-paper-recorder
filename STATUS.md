# Recorder status

Shift `20261220T1017-50612398032`, updated 2026-12-20 15:34:18 UTC. Paper only, public data, no keys, no orders.

This shift so far: 96,874 events, 5,698 book snapshots, 13 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 18,107 | 5 | 15:34:15 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,024 | 0 | 15:34:14 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,812 | 0 | 15:33:44 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 10,380 | 2 | 15:34:05 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,693 | 2 | 15:32:20 |
| Anthropic announces its own chip before 2028? | $100 | 8,834 | 0 | 15:34:15 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,129 | 0 | 15:34:11 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,969 | 0 | 15:18:35 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,926 | 4 | 15:34:12 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
