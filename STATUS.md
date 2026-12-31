# Recorder status

Shift `20261230T2125-52843134715`, updated 2026-12-31 01:42:46 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,052 events, 4,630 book snapshots, 29 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,067 | 2 | 01:42:32 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 391 | 5 | 01:28:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,223 | 2 | 01:42:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,081 | 0 | 01:42:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,696 | 0 | 01:42:28 |
| Anthropic announces its own chip before 2028? | $100 | 16,451 | 2 | 01:42:39 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,243 | 0 | 01:42:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,413 | 0 | 01:42:31 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,487 | 18 | 01:42:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
