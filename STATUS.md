# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 08:52:46 UTC. Paper only, public data, no keys, no orders.

This shift so far: 21,675 events, 2,722 book snapshots, 25 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 599 | 0 | 08:52:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 702 | 0 | 08:52:09 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,270 | 0 | 08:52:40 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 446 | 0 | 08:52:46 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 547 | 0 | 08:51:51 |
| Anthropic announces its own chip before 2028? | $100 | 2,586 | 0 | 08:52:44 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,642 | 19 | 08:52:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,663 | 0 | 08:51:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,220 | 6 | 08:52:41 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
