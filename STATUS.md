# Recorder status

Shift `20261220T1017-50612398032`, updated 2026-12-20 15:19:15 UTC. Paper only, public data, no keys, no orders.

This shift so far: 92,633 events, 5,428 book snapshots, 13 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 17,069 | 5 | 15:19:12 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 8,774 | 0 | 15:19:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,291 | 0 | 15:19:14 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 9,810 | 2 | 15:19:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,572 | 2 | 15:18:57 |
| Anthropic announces its own chip before 2028? | $100 | 8,134 | 0 | 15:19:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,676 | 0 | 15:19:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,969 | 0 | 15:18:35 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,348 | 4 | 15:19:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
