# Recorder status

Shift `20261210T0418-48470950826`, updated 2026-12-10 08:34:17 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,926 events, 4,606 book snapshots, 17 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,263 | 2 | 08:33:57 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 408 | 1 | 08:33:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,116 | 2 | 08:33:52 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,010 | 10 | 08:34:16 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,937 | 0 | 08:34:13 |
| Anthropic announces its own chip before 2028? | $100 | 3,639 | 0 | 08:33:54 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,732 | 0 | 08:34:16 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 616 | 0 | 08:29:47 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,205 | 2 | 08:33:53 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
