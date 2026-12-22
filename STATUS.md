# Recorder status

Shift `20261222T1229-51057542164`, updated 2026-12-22 17:00:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 86,144 events, 4,896 book snapshots, 41 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,333 | 0 | 17:00:30 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 14,980 | 0 | 17:00:32 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 15,146 | 0 | 17:00:33 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,349 | 32 | 17:00:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 9,369 | 0 | 17:00:34 |
| Anthropic announces its own chip before 2028? | $100 | 11,740 | 2 | 17:00:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 17,716 | 0 | 17:00:28 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,021 | 0 | 17:00:24 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,490 | 7 | 17:00:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
