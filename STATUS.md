# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 02:11:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 8,739 events, 828 book snapshots, 3 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 993 | 0 | 02:11:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 672 | 0 | 02:06:29 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,959 | 0 | 02:11:12 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 544 | 0 | 02:11:01 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 399 | 0 | 02:10:46 |
| Anthropic announces its own chip before 2028? | $100 | 2,041 | 0 | 02:11:12 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,109 | 0 | 02:11:11 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 292 | 0 | 02:11:02 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 731 | 3 | 02:11:04 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
