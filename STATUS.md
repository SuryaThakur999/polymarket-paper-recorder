# Recorder status

Shift `20261210T0418-48470950826`, updated 2026-12-10 07:34:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 18,111 events, 3,544 book snapshots, 17 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 976 | 2 | 07:33:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 294 | 1 | 07:33:48 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,592 | 2 | 07:34:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,485 | 10 | 07:34:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,582 | 0 | 07:33:48 |
| Anthropic announces its own chip before 2028? | $100 | 2,815 | 0 | 07:34:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,366 | 0 | 07:33:51 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 238 | 0 | 07:33:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,763 | 2 | 07:33:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
