# Recorder status

Shift `20261221T0454-50731252972`, updated 2026-12-21 08:10:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 58,957 events, 3,638 book snapshots, 71 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,102 | 2 | 08:10:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 14,108 | 0 | 08:09:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,709 | 0 | 08:10:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 996 | 0 | 08:09:58 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,146 | 0 | 08:10:00 |
| Anthropic announces its own chip before 2028? | $100 | 5,081 | 67 | 08:09:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,763 | 0 | 08:09:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,663 | 0 | 08:09:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,389 | 2 | 08:10:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
