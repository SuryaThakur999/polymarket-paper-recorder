# Recorder status

Shift `20261218T0526-50232183401`, updated 2026-12-18 10:57:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 94,911 events, 5,980 book snapshots, 24 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 14,204 | 0 | 10:57:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10,287 | 0 | 10:57:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 28,655 | 4 | 10:57:42 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,531 | 6 | 10:57:43 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 11,730 | 10 | 10:57:41 |
| Anthropic announces its own chip before 2028? | $100 | 3,086 | 2 | 10:57:30 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,073 | 2 | 10:57:37 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 12,076 | 0 | 10:57:35 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,269 | 0 | 10:57:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
