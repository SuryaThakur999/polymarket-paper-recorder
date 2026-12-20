# Recorder status

Shift `20261220T1017-50612398032`, updated 2026-12-20 15:04:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 88,531 events, 5,158 book snapshots, 13 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 16,288 | 5 | 15:04:12 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 8,393 | 0 | 15:04:11 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 16,787 | 0 | 15:04:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 9,181 | 2 | 15:03:58 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,405 | 2 | 15:03:57 |
| Anthropic announces its own chip before 2028? | $100 | 7,531 | 0 | 15:04:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,113 | 0 | 15:04:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,939 | 0 | 15:02:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,894 | 4 | 15:04:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
