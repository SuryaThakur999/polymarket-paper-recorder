# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 10:53:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 38,780 events, 4,870 book snapshots, 31 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,213 | 0 | 10:52:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,866 | 0 | 10:52:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,860 | 2 | 10:53:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,616 | 0 | 10:52:10 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,246 | 0 | 10:52:57 |
| Anthropic announces its own chip before 2028? | $100 | 5,287 | 2 | 10:53:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,862 | 21 | 10:53:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,914 | 0 | 10:53:02 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,916 | 6 | 10:53:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
