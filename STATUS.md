# Recorder status

Shift `20261223T2234-51454382172`, updated 2026-12-24 00:20:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 25,552 events, 1,916 book snapshots, 15 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,555 | 0 | 00:20:09 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,313 | 13 | 00:20:09 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,292 | 0 | 00:20:05 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 519 | 0 | 00:20:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,620 | 0 | 00:20:09 |
| Anthropic announces its own chip before 2028? | $100 | 3,469 | 0 | 00:20:08 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,038 | 2 | 00:19:51 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,229 | 0 | 00:19:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,517 | 0 | 00:20:07 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
