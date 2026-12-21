# Recorder status

Shift `20261221T0454-50731252972`, updated 2026-12-21 10:25:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 96,915 events, 6,050 book snapshots, 71 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 16,878 | 2 | 10:25:32 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 21,509 | 0 | 10:25:28 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,424 | 0 | 10:25:22 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,518 | 0 | 10:25:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,004 | 0 | 10:24:31 |
| Anthropic announces its own chip before 2028? | $100 | 7,116 | 67 | 10:25:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 19,364 | 0 | 10:25:26 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,308 | 0 | 10:25:32 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,794 | 2 | 10:25:11 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
