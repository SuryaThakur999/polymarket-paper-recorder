# Recorder status

Shift `20261220T0410-50579304690`, updated 2026-12-20 06:26:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,795 events, 2,456 book snapshots, 9 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,742 | 0 | 06:25:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,611 | 0 | 06:25:45 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,405 | 4 | 06:25:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,149 | 0 | 06:25:54 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,001 | 0 | 06:25:43 |
| Anthropic announces its own chip before 2028? | $100 | 2,963 | 4 | 06:25:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,826 | 0 | 06:25:57 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,371 | 0 | 06:25:46 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,727 | 1 | 06:25:16 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
