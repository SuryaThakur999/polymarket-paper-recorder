# Recorder status

Shift `20270101T1951-53190705683`, updated 2027-01-02 00:23:16 UTC. Paper only, public data, no keys, no orders.

This shift so far: 43,790 events, 4,868 book snapshots, 9 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,442 | 0 | 00:21:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,394 | 0 | 00:23:13 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,515 | 0 | 00:22:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,800 | 0 | 00:23:04 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,573 | 0 | 00:22:57 |
| Anthropic announces its own chip before 2028? | $100 | 7,467 | 0 | 00:23:16 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,032 | 2 | 00:23:16 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,768 | 0 | 00:23:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,803 | 7 | 00:23:13 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
