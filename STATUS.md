# Recorder status

Shift `20261209T1859-48380363572`, updated 2026-12-10 00:30:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,097 events, 5,988 book snapshots, 49 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,008 | 0 | 00:29:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 708 | 18 | 00:29:51 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,834 | 14 | 00:29:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,970 | 13 | 00:29:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,510 | 0 | 00:29:49 |
| Anthropic announces its own chip before 2028? | $100 | 4,741 | 0 | 00:29:48 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,892 | 2 | 00:30:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,045 | 0 | 00:27:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,389 | 2 | 00:29:04 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
