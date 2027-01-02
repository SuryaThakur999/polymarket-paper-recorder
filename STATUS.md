# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 10:07:57 UTC. Paper only, public data, no keys, no orders.

This shift so far: 31,908 events, 4,058 book snapshots, 29 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 949 | 0 | 10:06:24 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,056 | 0 | 10:07:49 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,150 | 0 | 10:07:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,151 | 0 | 10:07:30 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 943 | 0 | 10:07:04 |
| Anthropic announces its own chip before 2028? | $100 | 3,888 | 2 | 10:07:52 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 14,936 | 21 | 10:07:55 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,354 | 0 | 10:07:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,481 | 6 | 10:07:56 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
