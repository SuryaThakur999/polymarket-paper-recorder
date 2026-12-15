# Recorder status

Shift `20261215T0906-49504023560`, updated 2026-12-15 13:37:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 45,065 events, 4,958 book snapshots, 85 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 9,663 | 0 | 13:37:02 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,760 | 0 | 13:36:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,134 | 0 | 13:36:51 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,175 | 3 | 13:36:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,097 | 0 | 13:36:52 |
| Anthropic announces its own chip before 2028? | $100 | 4,038 | 1 | 13:36:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,529 | 81 | 13:37:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,864 | 0 | 13:36:22 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,805 | 0 | 13:36:55 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
