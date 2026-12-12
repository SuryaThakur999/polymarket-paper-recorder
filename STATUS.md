# Recorder status

Shift `20261211T1857-48853001028`, updated 2026-12-12 00:13:43 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,089 events, 5,682 book snapshots, 12 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,833 | 4 | 00:13:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,529 | 6 | 00:09:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,798 | 0 | 00:13:32 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,316 | 0 | 00:12:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,180 | 0 | 00:13:41 |
| Anthropic announces its own chip before 2028? | $100 | 7,588 | 0 | 00:12:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,326 | 0 | 00:13:38 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,046 | 2 | 00:13:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,473 | 0 | 00:13:17 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
