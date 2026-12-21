# Recorder status

Shift `20261221T1554-50839429674`, updated 2026-12-21 16:25:11 UTC. Paper only, public data, no keys, no orders.

This shift so far: 6,256 events, 558 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 780 | 0 | 16:25:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,418 | 0 | 16:25:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 983 | 0 | 16:25:08 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 345 | 0 | 16:25:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 654 | 0 | 16:25:11 |
| Anthropic announces its own chip before 2028? | $100 | 474 | 2 | 16:24:44 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,176 | 1 | 16:25:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 192 | 0 | 16:23:54 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 234 | 3 | 16:24:30 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
