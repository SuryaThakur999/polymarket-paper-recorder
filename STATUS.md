# Recorder status

Shift `20270101T1952-53190711737`, updated 2027-01-01 23:08:17 UTC. Paper only, public data, no keys, no orders.

This shift so far: 28,710 events, 3,534 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,950 | 0 | 23:07:57 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,973 | 0 | 23:08:08 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,011 | 0 | 23:08:15 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,138 | 0 | 23:08:16 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,155 | 0 | 23:08:08 |
| Anthropic announces its own chip before 2028? | $100 | 4,897 | 0 | 23:08:15 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,686 | 0 | 23:08:17 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,218 | 0 | 23:08:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,682 | 7 | 23:08:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
