# Recorder status

Shift `20261223T0603-51261877972`, updated 2026-12-23 09:19:11 UTC. Paper only, public data, no keys, no orders.

This shift so far: 41,042 events, 3,600 book snapshots, 2 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,315 | 0 | 09:18:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10,910 | 0 | 09:19:04 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,006 | 0 | 09:19:05 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,869 | 2 | 09:18:57 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,565 | 0 | 09:19:08 |
| Anthropic announces its own chip before 2028? | $100 | 4,678 | 0 | 09:19:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,555 | 0 | 09:19:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,427 | 0 | 09:14:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,717 | 0 | 09:18:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
