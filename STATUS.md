# Recorder status

Shift `20261231T2357-53058631063`, updated 2027-01-01 03:13:17 UTC. Paper only, public data, no keys, no orders.

This shift so far: 34,436 events, 3,552 book snapshots, 44 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,710 | 0 | 03:12:58 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,572 | 0 | 03:13:13 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,623 | 2 | 03:13:16 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,884 | 0 | 03:13:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,435 | 0 | 03:13:11 |
| Anthropic announces its own chip before 2028? | $100 | 8,934 | 0 | 03:13:12 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,762 | 2 | 03:13:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,266 | 0 | 03:13:06 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,250 | 40 | 03:13:07 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
