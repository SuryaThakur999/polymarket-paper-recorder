# Recorder status

Shift `20261223T1115-51318418396`, updated 2026-12-23 13:00:57 UTC. Paper only, public data, no keys, no orders.

This shift so far: 29,481 events, 1,950 book snapshots, 6 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,767 | 0 | 13:00:34 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,589 | 0 | 13:00:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,850 | 0 | 13:00:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,200 | 0 | 13:00:19 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,545 | 0 | 13:00:52 |
| Anthropic announces its own chip before 2028? | $100 | 2,170 | 0 | 13:00:54 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,365 | 0 | 13:00:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 56 | 0 | 12:55:06 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,939 | 6 | 13:00:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
