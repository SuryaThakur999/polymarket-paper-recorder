# Recorder status

Shift `20261223T2234-51454382172`, updated 2026-12-24 00:35:13 UTC. Paper only, public data, no keys, no orders.

This shift so far: 31,625 events, 2,168 book snapshots, 16 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,734 | 0 | 00:35:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10,588 | 14 | 00:34:22 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,892 | 0 | 00:35:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 627 | 0 | 00:34:24 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,947 | 0 | 00:35:01 |
| Anthropic announces its own chip before 2028? | $100 | 4,149 | 0 | 00:35:12 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,590 | 2 | 00:35:08 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,257 | 0 | 00:34:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,841 | 0 | 00:35:09 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
