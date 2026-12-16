# Recorder status

Shift `20261216T1424-49819038894`, updated 2026-12-16 19:25:27 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,551 events, 5,520 book snapshots, 20 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,595 | 0 | 19:25:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,688 | 5 | 19:24:54 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,775 | 0 | 19:24:02 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,863 | 0 | 19:24:45 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 10,000 | 0 | 19:24:56 |
| Anthropic announces its own chip before 2028? | $100 | 6,587 | 0 | 19:24:38 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,718 | 15 | 19:25:18 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,194 | 0 | 19:24:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,131 | 0 | 19:25:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
