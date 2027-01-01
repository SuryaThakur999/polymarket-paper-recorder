# Recorder status

Shift `20261231T2357-53058631063`, updated 2027-01-01 00:57:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 9,646 events, 1,114 book snapshots, 36 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 604 | 0 | 00:57:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,647 | 0 | 00:57:40 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 558 | 0 | 00:57:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 428 | 0 | 00:57:48 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 395 | 0 | 00:57:45 |
| Anthropic announces its own chip before 2028? | $100 | 3,068 | 0 | 00:57:44 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,054 | 2 | 00:57:36 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 503 | 0 | 00:57:51 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,389 | 34 | 00:57:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
