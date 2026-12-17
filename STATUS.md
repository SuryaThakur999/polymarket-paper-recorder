# Recorder status

Shift `20261217T0058-49946370310`, updated 2026-12-17 04:30:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 35,582 events, 3,834 book snapshots, 46 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,416 | 0 | 04:29:58 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,784 | 0 | 04:30:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,271 | 13 | 04:29:31 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,005 | 0 | 04:29:58 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,814 | 0 | 04:29:59 |
| Anthropic announces its own chip before 2028? | $100 | 3,201 | 0 | 04:29:51 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,302 | 33 | 04:30:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,746 | 0 | 04:22:49 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,043 | 0 | 04:29:58 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
