# Recorder status

Shift `20261231T2356-53058625598`, updated 2027-01-01 05:13:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 57,792 events, 5,682 book snapshots, 49 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,858 | 0 | 05:13:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,269 | 0 | 05:12:32 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,195 | 2 | 05:12:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,843 | 0 | 05:13:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,991 | 0 | 05:08:42 |
| Anthropic announces its own chip before 2028? | $100 | 14,263 | 0 | 05:13:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,221 | 7 | 05:13:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,514 | 0 | 05:13:21 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,638 | 40 | 05:13:30 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
