# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 11:53:13 UTC. Paper only, public data, no keys, no orders.

This shift so far: 45,866 events, 5,932 book snapshots, 31 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,396 | 0 | 11:52:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,448 | 0 | 11:48:33 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,197 | 2 | 11:52:08 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,015 | 0 | 11:52:39 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,924 | 0 | 11:53:04 |
| Anthropic announces its own chip before 2028? | $100 | 6,175 | 2 | 11:53:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 17,048 | 21 | 11:53:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,757 | 0 | 11:53:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,906 | 6 | 11:53:13 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
