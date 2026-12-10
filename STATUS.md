# Recorder status

Shift `20261210T0418-48470950826`, updated 2026-12-10 07:49:11 UTC. Paper only, public data, no keys, no orders.

This shift so far: 19,237 events, 3,814 book snapshots, 17 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,054 | 2 | 07:48:23 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 308 | 1 | 07:49:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,699 | 2 | 07:47:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,621 | 10 | 07:48:39 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,878 | 0 | 07:48:58 |
| Anthropic announces its own chip before 2028? | $100 | 3,018 | 0 | 07:49:10 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,454 | 0 | 07:48:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 296 | 0 | 07:45:03 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,909 | 2 | 07:48:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
