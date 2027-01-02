# Recorder status

Shift `20270102T0333-53242660483`, updated 2027-01-02 06:50:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 19,868 events, 3,528 book snapshots, 28 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 662 | 0 | 06:49:51 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 483 | 0 | 06:49:18 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,481 | 0 | 06:49:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,747 | 0 | 06:49:27 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 690 | 0 | 06:49:29 |
| Anthropic announces its own chip before 2028? | $100 | 3,177 | 0 | 06:49:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,788 | 0 | 06:49:48 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,973 | 0 | 06:49:40 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,867 | 28 | 06:50:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
