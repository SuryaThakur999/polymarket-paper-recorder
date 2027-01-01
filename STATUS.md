# Recorder status

Shift `20261231T2357-53058631063`, updated 2027-01-01 05:28:41 UTC. Paper only, public data, no keys, no orders.

This shift so far: 60,108 events, 5,970 book snapshots, 50 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,038 | 0 | 05:28:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,413 | 0 | 05:26:38 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,241 | 2 | 05:28:40 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,883 | 0 | 05:28:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,069 | 0 | 05:27:53 |
| Anthropic announces its own chip before 2028? | $100 | 14,845 | 0 | 05:28:23 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,815 | 8 | 05:28:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,648 | 0 | 05:28:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,156 | 40 | 05:28:37 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
