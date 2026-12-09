# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 08:00:38 UTC. Paper only, public data, no keys, no orders.

This shift so far: 17,462 events, 1,412 book snapshots, 10 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 440 | 0 | 07:59:37 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 302 | 0 | 08:00:13 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 450 | 2 | 08:00:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,617 | 6 | 08:00:34 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,107 | 0 | 08:00:37 |
| Anthropic announces its own chip before 2028? | $100 | 977 | 0 | 08:00:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 760 | 2 | 08:00:12 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,594 | 0 | 08:00:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,215 | 0 | 08:00:36 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
