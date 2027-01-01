# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-01 22:14:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 4,864 events, 560 book snapshots, 3 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 592 | 0 | 22:13:18 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 849 | 0 | 22:13:48 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 274 | 0 | 22:13:15 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 120 | 0 | 22:13:30 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 348 | 0 | 22:14:03 |
| Anthropic announces its own chip before 2028? | $100 | 747 | 0 | 22:14:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 804 | 0 | 22:13:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 360 | 0 | 22:13:53 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 770 | 3 | 22:14:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
