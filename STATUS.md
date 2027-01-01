# Recorder status

Shift `20261231T2357-53058631063`, updated 2027-01-01 03:43:21 UTC. Paper only, public data, no keys, no orders.

This shift so far: 41,298 events, 4,092 book snapshots, 44 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,025 | 0 | 03:43:12 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,250 | 0 | 03:40:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,944 | 2 | 03:43:16 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,338 | 0 | 03:42:49 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,739 | 0 | 03:43:15 |
| Anthropic announces its own chip before 2028? | $100 | 10,053 | 0 | 03:43:19 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,148 | 2 | 03:43:12 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,342 | 0 | 03:39:43 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,459 | 40 | 03:43:19 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
