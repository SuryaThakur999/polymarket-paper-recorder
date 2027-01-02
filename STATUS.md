# Recorder status

Shift `20270101T1951-53190705683`, updated 2027-01-02 00:38:19 UTC. Paper only, public data, no keys, no orders.

This shift so far: 46,869 events, 5,150 book snapshots, 23 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,448 | 0 | 00:29:31 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,663 | 0 | 00:37:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,915 | 0 | 00:38:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,969 | 0 | 00:38:05 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,668 | 0 | 00:37:41 |
| Anthropic announces its own chip before 2028? | $100 | 7,992 | 0 | 00:38:19 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,735 | 16 | 00:38:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,277 | 0 | 00:38:14 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,202 | 7 | 00:38:10 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
