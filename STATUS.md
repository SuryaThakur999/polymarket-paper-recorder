# Recorder status

Shift `20270101T1951-53190705683`, updated 2027-01-02 01:08:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 52,847 events, 5,694 book snapshots, 35 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,460 | 0 | 01:01:55 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,334 | 0 | 01:08:24 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,371 | 2 | 01:08:09 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,318 | 0 | 01:08:18 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,857 | 0 | 01:07:41 |
| Anthropic announces its own chip before 2028? | $100 | 9,392 | 0 | 01:08:22 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,065 | 26 | 01:08:18 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,197 | 0 | 01:08:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,853 | 7 | 01:08:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
