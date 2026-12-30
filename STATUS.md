# Recorder status

Shift `20261230T0002-52642031424`, updated 2026-12-30 03:18:46 UTC. Paper only, public data, no keys, no orders.

This shift so far: 31,232 events, 3,536 book snapshots, 39 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,112 | 0 | 03:18:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 302 | 0 | 03:02:12 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,599 | 1 | 03:18:42 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,111 | 0 | 03:18:45 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 282 | 0 | 03:12:02 |
| Anthropic announces its own chip before 2028? | $100 | 11,759 | 0 | 03:18:43 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,030 | 2 | 03:18:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 861 | 0 | 03:17:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,176 | 36 | 03:18:31 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
