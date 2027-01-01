# Recorder status

Shift `20261231T2356-53058625598`, updated 2027-01-01 03:58:21 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,922 events, 4,344 book snapshots, 44 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,176 | 0 | 03:58:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,750 | 0 | 03:58:16 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,170 | 2 | 03:58:21 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,570 | 0 | 03:58:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,881 | 0 | 03:58:12 |
| Anthropic announces its own chip before 2028? | $100 | 10,444 | 0 | 03:58:19 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,369 | 2 | 03:58:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,351 | 0 | 03:56:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,211 | 40 | 03:58:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
