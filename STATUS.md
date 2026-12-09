# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 10:00:58 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,028 events, 3,662 book snapshots, 28 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 800 | 0 | 10:00:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 657 | 0 | 10:00:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,378 | 2 | 10:00:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 11,856 | 16 | 10:00:42 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,952 | 0 | 10:00:50 |
| Anthropic announces its own chip before 2028? | $100 | 3,463 | 4 | 09:59:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,460 | 4 | 10:00:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,902 | 2 | 10:00:48 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,560 | 0 | 10:00:16 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
