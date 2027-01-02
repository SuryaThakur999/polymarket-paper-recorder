# Recorder status

Shift `20270102T0333-53242660483`, updated 2027-01-02 08:50:20 UTC. Paper only, public data, no keys, no orders.

This shift so far: 38,377 events, 5,692 book snapshots, 53 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,112 | 0 | 08:50:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,075 | 0 | 08:47:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,531 | 0 | 08:49:14 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,116 | 0 | 08:49:34 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,135 | 0 | 08:50:06 |
| Anthropic announces its own chip before 2028? | $100 | 5,242 | 0 | 08:49:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 16,147 | 19 | 08:50:11 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,294 | 0 | 08:50:09 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,725 | 34 | 08:50:17 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
