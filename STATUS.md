# Recorder status

Shift `20261219T1027-50476225600`, updated 2026-12-19 11:58:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 19,860 events, 1,654 book snapshots, 16 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,249 | 2 | 11:57:57 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,802 | 2 | 11:57:48 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,008 | 0 | 11:57:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 502 | 2 | 11:57:57 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 956 | 0 | 11:55:21 |
| Anthropic announces its own chip before 2028? | $100 | 2,576 | 0 | 11:57:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,390 | 6 | 11:57:30 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,264 | 4 | 11:46:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,113 | 0 | 11:57:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
