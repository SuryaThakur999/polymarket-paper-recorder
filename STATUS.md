# Recorder status

Shift `20261225T1715-51820260075`, updated 2026-12-25 20:16:28 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,335 events, 3,240 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,614 | 0 | 20:15:53 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 54 | 0 | 20:04:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,079 | 0 | 20:16:20 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,006 | 0 | 20:16:12 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,580 | 0 | 20:16:13 |
| Anthropic announces its own chip before 2028? | $100 | 13,360 | 0 | 20:16:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,562 | 0 | 20:16:23 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,915 | 0 | 20:15:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,165 | 2 | 20:16:13 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
