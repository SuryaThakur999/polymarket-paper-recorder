# Recorder status

Shift `20261213T1108-49102060863`, updated 2026-12-13 15:54:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 41,616 events, 5,168 book snapshots, 56 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,529 | 0 | 15:54:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,395 | 0 | 15:53:13 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,606 | 40 | 15:54:34 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 240 | 0 | 15:54:12 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 9,020 | 2 | 15:54:26 |
| Anthropic announces its own chip before 2028? | $100 | 2,961 | 8 | 15:54:05 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,997 | 0 | 15:54:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,361 | 0 | 15:54:35 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,507 | 6 | 15:54:34 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
