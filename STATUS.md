# Recorder status

Shift `20261216T0045-49686400153`, updated 2026-12-16 05:31:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,551 events, 5,176 book snapshots, 65 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 10,421 | 0 | 05:31:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,566 | 0 | 05:31:02 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,350 | 0 | 05:31:26 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,459 | 0 | 05:31:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,141 | 4 | 05:31:33 |
| Anthropic announces its own chip before 2028? | $100 | 3,647 | 6 | 05:31:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,634 | 55 | 05:30:48 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,960 | 0 | 05:30:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,373 | 0 | 05:31:14 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
