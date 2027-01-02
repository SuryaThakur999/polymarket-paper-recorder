# Recorder status

Shift `20270102T0333-53242665837`, updated 2027-01-02 08:50:33 UTC. Paper only, public data, no keys, no orders.

This shift so far: 38,405 events, 5,674 book snapshots, 53 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,123 | 0 | 08:50:23 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,074 | 0 | 08:47:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,531 | 0 | 08:49:14 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,116 | 0 | 08:50:29 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,136 | 0 | 08:50:20 |
| Anthropic announces its own chip before 2028? | $100 | 5,253 | 0 | 08:50:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 16,153 | 19 | 08:50:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,294 | 0 | 08:50:09 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,725 | 34 | 08:50:32 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
