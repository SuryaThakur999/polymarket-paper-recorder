# Recorder status

Shift `20270101T0722-53106303897`, updated 2027-01-01 12:08:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,887 events, 5,196 book snapshots, 64 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,783 | 0 | 12:08:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,458 | 2 | 12:07:53 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,760 | 0 | 12:08:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,061 | 0 | 12:07:45 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,259 | 0 | 12:08:16 |
| Anthropic announces its own chip before 2028? | $100 | 13,822 | 7 | 12:08:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,862 | 17 | 12:08:30 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,532 | 17 | 12:07:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,350 | 21 | 12:08:30 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
