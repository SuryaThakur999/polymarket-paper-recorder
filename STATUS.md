# Recorder status

Shift `20261221T0543-50737278785`, updated 2026-12-21 10:59:21 UTC. Paper only, public data, no keys, no orders.

This shift so far: 90,048 events, 5,740 book snapshots, 69 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 16,065 | 2 | 10:58:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 19,268 | 0 | 10:59:21 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,175 | 0 | 10:59:16 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,560 | 0 | 10:59:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,644 | 0 | 10:59:13 |
| Anthropic announces its own chip before 2028? | $100 | 6,447 | 66 | 10:58:43 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 18,396 | 0 | 10:59:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,871 | 0 | 10:58:02 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,622 | 1 | 10:59:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
