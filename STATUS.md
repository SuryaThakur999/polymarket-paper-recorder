# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-01 23:29:20 UTC. Paper only, public data, no keys, no orders.

This shift so far: 18,680 events, 1,892 book snapshots, 3 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,051 | 0 | 23:23:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,094 | 0 | 23:17:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,404 | 0 | 23:29:16 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 589 | 0 | 23:28:37 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,099 | 0 | 23:29:16 |
| Anthropic announces its own chip before 2028? | $100 | 3,059 | 0 | 23:29:05 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,578 | 0 | 23:29:18 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,619 | 0 | 23:28:50 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,187 | 3 | 23:29:16 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
