# Recorder status

Shift `20261210T2240-48664785924`, updated 2026-12-11 00:56:08 UTC. Paper only, public data, no keys, no orders.

This shift so far: 14,664 events, 2,474 book snapshots, 12 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 244 | 0 | 00:55:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,653 | 0 | 00:54:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,335 | 0 | 00:55:52 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,643 | 1 | 00:55:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,307 | 0 | 00:55:16 |
| Anthropic announces its own chip before 2028? | $100 | 1,349 | 0 | 00:55:55 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,132 | 5 | 00:56:08 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,521 | 2 | 00:56:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,480 | 4 | 00:55:20 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
