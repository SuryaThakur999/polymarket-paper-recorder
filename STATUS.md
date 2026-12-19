# Recorder status

Shift `20261219T1027-50476225600`, updated 2026-12-19 12:28:06 UTC. Paper only, public data, no keys, no orders.

This shift so far: 25,293 events, 2,194 book snapshots, 16 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,113 | 2 | 12:27:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,115 | 2 | 12:27:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,532 | 0 | 12:27:53 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 634 | 2 | 12:27:33 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,243 | 0 | 12:27:54 |
| Anthropic announces its own chip before 2028? | $100 | 3,212 | 0 | 12:27:54 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,813 | 6 | 12:28:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,699 | 4 | 12:27:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,932 | 0 | 12:28:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
