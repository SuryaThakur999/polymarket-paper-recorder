# Recorder status

Shift `20261228T0612-52237484997`, updated 2026-12-28 10:58:50 UTC. Paper only, public data, no keys, no orders.

This shift so far: 72,068 events, 5,314 book snapshots, 89 trades, 4 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,869 | 0 | 10:58:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,348 | 0 | 10:58:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,920 | 0 | 10:58:50 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,658 | 0 | 10:58:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,518 | 0 | 10:58:40 |
| Anthropic announces its own chip before 2028? | $100 | 28,838 | 22 | 10:58:48 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,067 | 65 | 10:58:44 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,013 | 0 | 10:58:30 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 13,837 | 2 | 10:58:46 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
