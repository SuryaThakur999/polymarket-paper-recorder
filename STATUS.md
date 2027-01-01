# Recorder status

Shift `20270101T1951-53190705683`, updated 2027-01-01 22:22:54 UTC. Paper only, public data, no keys, no orders.

This shift so far: 20,894 events, 2,724 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,708 | 0 | 22:22:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,169 | 0 | 22:22:38 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 788 | 0 | 22:22:54 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 966 | 0 | 22:22:46 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,644 | 0 | 22:22:53 |
| Anthropic announces its own chip before 2028? | $100 | 3,508 | 0 | 22:22:52 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,653 | 0 | 22:22:48 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,509 | 0 | 22:22:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,949 | 7 | 22:22:48 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
