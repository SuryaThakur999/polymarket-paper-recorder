# Recorder status

Shift `20270101T0722-53106303897`, updated 2027-01-01 07:52:54 UTC. Paper only, public data, no keys, no orders.

This shift so far: 2,646 events, 574 book snapshots, 17 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 280 | 0 | 07:52:52 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7 | 0 | 07:51:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 145 | 0 | 07:52:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 76 | 0 | 07:52:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 118 | 0 | 07:51:59 |
| Anthropic announces its own chip before 2028? | $100 | 891 | 0 | 07:52:43 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 527 | 3 | 07:52:48 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 118 | 10 | 07:50:50 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 484 | 4 | 07:52:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
