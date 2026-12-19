# Recorder status

Shift `20261219T1027-50476225600`, updated 2026-12-19 11:12:54 UTC. Paper only, public data, no keys, no orders.

This shift so far: 12,345 events, 842 book snapshots, 14 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,429 | 2 | 11:12:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,284 | 2 | 11:12:51 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,306 | 0 | 11:12:49 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 355 | 2 | 11:12:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 629 | 0 | 11:12:53 |
| Anthropic announces its own chip before 2028? | $100 | 1,402 | 0 | 11:12:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 908 | 6 | 11:12:48 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,555 | 2 | 11:12:51 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,477 | 0 | 11:12:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
