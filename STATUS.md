# Recorder status

Shift `20270101T0722-53106309445`, updated 2027-01-01 09:38:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 18,238 events, 2,480 book snapshots, 42 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,551 | 0 | 09:37:55 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 638 | 0 | 09:20:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 608 | 0 | 09:37:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 417 | 0 | 09:37:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 950 | 0 | 09:38:17 |
| Anthropic announces its own chip before 2028? | $100 | 5,778 | 4 | 09:38:19 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,611 | 17 | 09:38:16 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 813 | 17 | 09:38:14 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,872 | 4 | 09:38:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
