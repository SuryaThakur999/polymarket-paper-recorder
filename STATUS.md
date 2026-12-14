# Recorder status

Shift `20261214T1730-49348375978`, updated 2026-12-14 22:31:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 35,657 events, 5,428 book snapshots, 62 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,687 | 0 | 22:31:03 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,467 | 2 | 22:28:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,366 | 0 | 22:30:31 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,077 | 0 | 22:30:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,194 | 0 | 22:30:45 |
| Anthropic announces its own chip before 2028? | $100 | 4,421 | 0 | 22:30:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,813 | 55 | 22:31:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,809 | 2 | 22:30:53 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,823 | 3 | 22:30:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
