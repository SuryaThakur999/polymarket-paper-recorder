# Recorder status

Shift `20261211T0331-48706429882`, updated 2026-12-11 07:02:28 UTC. Paper only, public data, no keys, no orders.

This shift so far: 22,900 events, 3,796 book snapshots, 18 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,406 | 1 | 07:01:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 668 | 0 | 07:02:27 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,661 | 0 | 07:02:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,631 | 2 | 06:59:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,736 | 0 | 07:02:27 |
| Anthropic announces its own chip before 2028? | $100 | 6,324 | 0 | 07:02:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,782 | 0 | 07:02:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,565 | 15 | 07:02:03 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,127 | 0 | 07:02:14 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
