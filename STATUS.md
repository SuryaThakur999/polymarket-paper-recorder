# Recorder status

Shift `20261229T1327-52530541586`, updated 2026-12-29 16:28:32 UTC. Paper only, public data, no keys, no orders.

This shift so far: 37,061 events, 3,318 book snapshots, 10 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,097 | 6 | 16:28:31 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 398 | 0 | 16:27:57 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,050 | 1 | 16:28:13 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,274 | 0 | 16:28:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 783 | 0 | 16:28:27 |
| Anthropic announces its own chip before 2028? | $100 | 10,672 | 0 | 16:28:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,187 | 0 | 16:28:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 434 | 2 | 16:23:08 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,166 | 1 | 16:28:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
