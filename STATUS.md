# Recorder status

Shift `20261231T2357-53058631063`, updated 2027-01-01 01:12:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 11,994 events, 1,390 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 715 | 0 | 01:12:54 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,991 | 0 | 01:12:41 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 787 | 0 | 01:12:31 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 506 | 0 | 01:12:46 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 507 | 0 | 01:12:50 |
| Anthropic announces its own chip before 2028? | $100 | 3,479 | 0 | 01:12:52 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,282 | 2 | 01:12:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 575 | 0 | 01:12:40 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,152 | 38 | 01:12:46 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
