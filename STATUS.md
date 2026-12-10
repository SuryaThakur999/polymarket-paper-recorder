# Recorder status

Shift `20261210T0418-48470950826`, updated 2026-12-10 08:04:13 UTC. Paper only, public data, no keys, no orders.

This shift so far: 20,432 events, 4,084 book snapshots, 17 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,138 | 2 | 08:04:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 330 | 1 | 08:03:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,793 | 2 | 08:03:30 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,851 | 10 | 08:04:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,176 | 0 | 08:04:09 |
| Anthropic announces its own chip before 2028? | $100 | 3,202 | 0 | 08:03:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,535 | 0 | 08:04:07 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 379 | 0 | 07:58:21 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,028 | 2 | 08:03:58 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
