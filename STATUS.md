# Recorder status

Shift `20270101T0722-53106303897`, updated 2027-01-01 08:53:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 12,265 events, 1,670 book snapshots, 42 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,100 | 0 | 08:53:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 372 | 0 | 08:51:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 496 | 0 | 08:51:50 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 302 | 0 | 08:52:18 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 558 | 0 | 08:52:47 |
| Anthropic announces its own chip before 2028? | $100 | 3,770 | 4 | 08:53:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,825 | 17 | 08:52:56 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 450 | 17 | 08:52:55 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,392 | 4 | 08:52:38 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
