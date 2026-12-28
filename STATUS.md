# Recorder status

Shift `20261228T1244-52297593826`, updated 2026-12-28 15:00:49 UTC. Paper only, public data, no keys, no orders.

This shift so far: 35,281 events, 2,514 book snapshots, 47 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,423 | 0 | 15:00:35 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,386 | 0 | 15:00:39 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,863 | 0 | 15:00:47 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 973 | 0 | 15:00:44 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 422 | 0 | 15:00:39 |
| Anthropic announces its own chip before 2028? | $100 | 13,008 | 29 | 15:00:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,395 | 16 | 15:00:40 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,051 | 0 | 15:00:40 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,760 | 2 | 15:00:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
