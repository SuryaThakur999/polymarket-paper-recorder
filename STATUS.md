# Recorder status

Shift `20270102T0333-53242660483`, updated 2027-01-02 04:04:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 2,912 events, 564 book snapshots, 14 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 76 | 0 | 04:02:12 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 36 | 0 | 04:04:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 217 | 0 | 04:04:16 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 286 | 0 | 04:03:53 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 112 | 0 | 04:04:28 |
| Anthropic announces its own chip before 2028? | $100 | 471 | 0 | 04:04:32 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 575 | 0 | 04:04:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 214 | 0 | 04:04:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 925 | 14 | 04:04:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
