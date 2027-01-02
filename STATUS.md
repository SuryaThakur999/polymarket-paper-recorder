# Recorder status

Shift `20270102T1222-53296692023`, updated 2027-01-02 13:53:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 19,294 events, 1,758 book snapshots, 17 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 435 | 0 | 13:52:38 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 650 | 0 | 13:53:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 129 | 0 | 13:52:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 848 | 0 | 13:52:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 937 | 0 | 13:53:00 |
| Anthropic announces its own chip before 2028? | $100 | 1,382 | 0 | 13:52:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,089 | 2 | 13:53:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,124 | 0 | 13:52:53 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,701 | 15 | 13:53:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
