# Recorder status

Shift `20261221T0454-50731252972`, updated 2026-12-21 10:10:32 UTC. Paper only, public data, no keys, no orders.

This shift so far: 93,069 events, 5,780 book snapshots, 71 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 16,141 | 2 | 10:10:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 20,888 | 0 | 10:10:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,020 | 0 | 10:10:21 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,403 | 0 | 10:10:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,942 | 0 | 10:09:23 |
| Anthropic announces its own chip before 2028? | $100 | 6,923 | 67 | 10:09:49 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 18,333 | 0 | 10:10:27 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,146 | 0 | 10:10:16 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,273 | 2 | 10:10:07 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
