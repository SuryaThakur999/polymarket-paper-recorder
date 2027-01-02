# Recorder status

Shift `20270101T1951-53190705683`, updated 2027-01-02 00:53:21 UTC. Paper only, public data, no keys, no orders.

This shift so far: 49,875 events, 5,424 book snapshots, 35 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,454 | 0 | 00:51:34 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,017 | 0 | 00:53:19 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,260 | 2 | 00:53:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,148 | 0 | 00:53:12 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,775 | 0 | 00:53:17 |
| Anthropic announces its own chip before 2028? | $100 | 8,447 | 0 | 00:53:21 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,520 | 26 | 00:53:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,763 | 0 | 00:53:12 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,491 | 7 | 00:53:21 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
