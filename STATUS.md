# Recorder status

Shift `20270101T1952-53190711737`, updated 2027-01-01 21:23:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 11,817 events, 1,642 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 678 | 0 | 21:22:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,506 | 0 | 21:21:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 252 | 0 | 21:22:02 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 679 | 0 | 21:22:53 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 963 | 0 | 21:22:37 |
| Anthropic announces its own chip before 2028? | $100 | 2,169 | 0 | 21:22:40 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,212 | 0 | 21:22:48 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 915 | 0 | 21:22:49 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,443 | 4 | 21:23:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
