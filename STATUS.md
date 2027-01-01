# Recorder status

Shift `20270101T0722-53106303897`, updated 2027-01-01 08:38:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 10,260 events, 1,400 book snapshots, 42 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,806 | 0 | 08:37:54 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 209 | 0 | 08:37:54 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 450 | 0 | 08:37:35 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 259 | 0 | 08:37:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 444 | 0 | 08:37:57 |
| Anthropic announces its own chip before 2028? | $100 | 3,380 | 4 | 08:38:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,378 | 17 | 08:37:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 365 | 17 | 08:37:55 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 969 | 4 | 08:38:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
