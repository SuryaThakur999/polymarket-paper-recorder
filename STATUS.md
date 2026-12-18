# Recorder status

Shift `20261218T1040-50278094991`, updated 2026-12-18 15:56:34 UTC. Paper only, public data, no keys, no orders.

This shift so far: 76,832 events, 5,752 book snapshots, 15 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,700 | 0 | 15:56:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,199 | 0 | 15:56:33 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 23,423 | 2 | 15:56:18 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,774 | 0 | 15:55:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,087 | 4 | 15:56:24 |
| Anthropic announces its own chip before 2028? | $100 | 4,720 | 2 | 15:56:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,847 | 0 | 15:55:50 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 9,357 | 0 | 15:55:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,725 | 7 | 15:56:28 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
