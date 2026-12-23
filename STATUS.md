# Recorder status

Shift `20261223T0205-51224549213`, updated 2026-12-23 07:50:57 UTC. Paper only, public data, no keys, no orders.

This shift so far: 80,783 events, 6,270 book snapshots, 12 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,504 | 0 | 07:50:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 18,932 | 5 | 07:50:20 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,030 | 0 | 07:50:12 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 9,250 | 5 | 07:50:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,381 | 0 | 07:50:24 |
| Anthropic announces its own chip before 2028? | $100 | 13,860 | 2 | 07:50:33 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,129 | 0 | 07:50:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,103 | 0 | 07:47:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,594 | 0 | 07:50:42 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
