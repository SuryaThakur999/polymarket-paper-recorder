# Recorder status

Shift `20261218T1040-50278094991`, updated 2026-12-18 12:40:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,325 events, 2,214 book snapshots, 2 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,761 | 0 | 12:40:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,346 | 0 | 12:40:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,412 | 2 | 12:40:49 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,240 | 0 | 12:40:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,067 | 0 | 12:40:22 |
| Anthropic announces its own chip before 2028? | $100 | 1,794 | 0 | 12:40:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,990 | 0 | 12:40:43 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,753 | 0 | 12:40:53 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,962 | 0 | 12:40:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
