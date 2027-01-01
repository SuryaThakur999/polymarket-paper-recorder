# Recorder status

Shift `20270101T1952-53190711737`, updated 2027-01-01 22:38:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,707 events, 2,994 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,789 | 0 | 22:36:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,563 | 0 | 22:38:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 902 | 0 | 22:38:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 998 | 0 | 22:37:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,792 | 0 | 22:38:12 |
| Anthropic announces its own chip before 2028? | $100 | 3,956 | 0 | 22:38:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,948 | 0 | 22:38:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,654 | 0 | 22:37:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,105 | 7 | 22:38:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
