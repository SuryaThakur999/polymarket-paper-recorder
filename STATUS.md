# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-01 21:59:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 2,328 events, 290 book snapshots, 3 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 282 | 0 | 21:58:54 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 438 | 0 | 21:58:38 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 128 | 0 | 21:59:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 80 | 0 | 21:58:17 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 158 | 0 | 21:58:40 |
| Anthropic announces its own chip before 2028? | $100 | 211 | 0 | 21:58:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 375 | 0 | 21:59:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 139 | 0 | 21:58:57 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 517 | 3 | 21:59:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
