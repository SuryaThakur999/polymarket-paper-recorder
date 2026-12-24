# Recorder status

Shift `20261224T1744-51637061987`, updated 2026-12-24 23:01:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 67,942 events, 5,676 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 18,648 | 0 | 23:00:55 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,815 | 1 | 23:00:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,935 | 0 | 23:01:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,758 | 0 | 23:00:58 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,146 | 6 | 23:00:27 |
| Anthropic announces its own chip before 2028? | $100 | 13,349 | 0 | 23:01:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,398 | 0 | 23:00:55 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,695 | 0 | 22:59:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,198 | 0 | 23:00:59 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
