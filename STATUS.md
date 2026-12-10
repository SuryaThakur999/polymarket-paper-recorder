# Recorder status

Shift `20261210T0418-48470950826`, updated 2026-12-10 08:49:19 UTC. Paper only, public data, no keys, no orders.

This shift so far: 25,673 events, 4,876 book snapshots, 17 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,308 | 2 | 08:47:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 425 | 1 | 08:48:41 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,248 | 2 | 08:47:32 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,723 | 10 | 08:49:17 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,249 | 0 | 08:48:36 |
| Anthropic announces its own chip before 2028? | $100 | 3,824 | 0 | 08:49:15 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,869 | 0 | 08:48:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 709 | 0 | 08:43:31 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,318 | 2 | 08:48:16 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
