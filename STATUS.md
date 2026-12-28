# Recorder status

Shift `20261228T0639-52241159282`, updated 2026-12-28 10:41:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 59,179 events, 4,390 book snapshots, 36 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,096 | 0 | 10:41:05 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,213 | 0 | 10:40:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,861 | 0 | 10:40:53 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,328 | 0 | 10:40:49 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,259 | 0 | 10:40:27 |
| Anthropic announces its own chip before 2028? | $100 | 24,504 | 5 | 10:41:06 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,250 | 29 | 10:41:07 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,743 | 0 | 10:41:06 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,927 | 2 | 10:41:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
