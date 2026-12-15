# Recorder status

Shift `20261215T0906-49504023560`, updated 2026-12-15 13:22:02 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,541 events, 4,688 book snapshots, 85 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 9,075 | 0 | 13:21:59 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,598 | 0 | 13:21:28 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,518 | 0 | 13:21:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,125 | 3 | 13:21:27 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,786 | 0 | 13:21:58 |
| Anthropic announces its own chip before 2028? | $100 | 3,805 | 1 | 13:21:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,422 | 81 | 13:21:44 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,806 | 0 | 13:14:40 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,406 | 0 | 13:21:27 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
