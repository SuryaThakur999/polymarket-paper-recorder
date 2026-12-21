# Recorder status

Shift `20261221T0454-50731252972`, updated 2026-12-21 08:25:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 64,011 events, 3,908 book snapshots, 71 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,927 | 2 | 08:25:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 15,218 | 0 | 08:25:02 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,718 | 0 | 08:25:08 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,113 | 0 | 08:24:19 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,503 | 0 | 08:25:10 |
| Anthropic announces its own chip before 2028? | $100 | 5,374 | 67 | 08:25:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,714 | 0 | 08:25:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,692 | 0 | 08:24:36 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,752 | 2 | 08:25:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
