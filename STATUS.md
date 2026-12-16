# Recorder status

Shift `20261216T1424-49819038894`, updated 2026-12-16 15:09:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 5,038 events, 864 book snapshots, 5 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 425 | 0 | 15:09:36 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 238 | 5 | 15:09:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 76 | 0 | 15:06:47 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 168 | 0 | 15:09:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 578 | 0 | 15:06:32 |
| Anthropic announces its own chip before 2028? | $100 | 1,104 | 0 | 15:09:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 272 | 0 | 15:09:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,665 | 0 | 15:09:32 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 512 | 0 | 15:09:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
