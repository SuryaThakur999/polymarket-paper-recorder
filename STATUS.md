# Recorder status

Shift `20261223T0603-51261877972`, updated 2026-12-23 07:48:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 22,730 events, 1,980 book snapshots, 2 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 885 | 0 | 07:48:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,256 | 0 | 07:48:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,655 | 0 | 07:48:46 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,428 | 2 | 07:48:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,199 | 0 | 07:48:54 |
| Anthropic announces its own chip before 2028? | $100 | 3,018 | 0 | 07:48:52 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,344 | 0 | 07:48:41 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 969 | 0 | 07:47:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,976 | 0 | 07:48:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
