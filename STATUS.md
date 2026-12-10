# Recorder status

Shift `20261210T0851-48508623101`, updated 2026-12-10 14:22:32 UTC. Paper only, public data, no keys, no orders.

This shift so far: 52,609 events, 6,012 book snapshots, 72 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 813 | 0 | 14:21:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 571 | 0 | 14:21:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,658 | 30 | 14:22:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 13,737 | 4 | 14:22:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,672 | 0 | 14:22:31 |
| Anthropic announces its own chip before 2028? | $100 | 3,682 | 0 | 14:22:15 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,959 | 30 | 14:22:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 12,356 | 0 | 14:22:28 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,161 | 8 | 14:21:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
