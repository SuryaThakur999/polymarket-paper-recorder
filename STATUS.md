# Recorder status

Shift `20261208T1036-48041447979`, updated 2026-12-08 15:22:34 UTC. Paper only, public data, no keys, no orders.

This shift so far: 26,001 events, 5,186 book snapshots, 47 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 680 | 5 | 15:21:52 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 709 | 8 | 15:22:11 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,488 | 6 | 15:22:32 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,234 | 12 | 15:22:26 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,336 | 0 | 15:22:33 |
| Anthropic announces its own chip before 2028? | $100 | 4,336 | 4 | 15:22:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,246 | 4 | 15:22:08 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,006 | 4 | 15:22:32 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,966 | 4 | 15:22:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
