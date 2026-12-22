# Recorder status

Shift `20261222T1229-51057532491`, updated 2026-12-22 18:00:50 UTC. Paper only, public data, no keys, no orders.

This shift so far: 105,955 events, 6,018 book snapshots, 47 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,409 | 0 | 18:00:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 16,976 | 0 | 18:00:40 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,921 | 0 | 18:00:49 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,664 | 34 | 18:00:49 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 11,907 | 0 | 18:00:47 |
| Anthropic announces its own chip before 2028? | $100 | 16,078 | 6 | 18:00:49 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 23,021 | 0 | 18:00:49 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,674 | 0 | 18:00:40 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,305 | 7 | 18:00:41 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
