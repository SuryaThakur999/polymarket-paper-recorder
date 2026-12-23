# Recorder status

Shift `20261223T0603-51261877972`, updated 2026-12-23 10:19:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 56,713 events, 4,672 book snapshots, 16 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,942 | 0 | 10:19:16 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 14,139 | 0 | 10:19:16 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,249 | 0 | 10:19:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,865 | 8 | 10:19:22 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,515 | 0 | 10:19:17 |
| Anthropic announces its own chip before 2028? | $100 | 5,637 | 0 | 10:19:13 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,919 | 8 | 10:19:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,577 | 0 | 10:16:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,870 | 0 | 10:19:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
