# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 11:23:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,392 events, 5,392 book snapshots, 31 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,287 | 0 | 11:22:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,168 | 0 | 11:23:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,090 | 2 | 11:21:49 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,858 | 0 | 11:23:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,582 | 0 | 11:23:05 |
| Anthropic announces its own chip before 2028? | $100 | 5,700 | 2 | 11:22:57 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 16,490 | 21 | 11:23:03 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,336 | 0 | 11:22:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,881 | 6 | 11:23:07 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
