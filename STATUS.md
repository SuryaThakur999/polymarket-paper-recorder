# Recorder status

Shift `20261222T1229-51057542164`, updated 2026-12-22 15:00:13 UTC. Paper only, public data, no keys, no orders.

This shift so far: 54,272 events, 2,754 book snapshots, 41 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,077 | 0 | 15:00:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,587 | 0 | 15:00:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,664 | 0 | 15:00:05 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,874 | 32 | 14:59:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,611 | 0 | 15:00:11 |
| Anthropic announces its own chip before 2028? | $100 | 7,107 | 2 | 15:00:05 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,189 | 0 | 15:00:10 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,021 | 0 | 15:00:12 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,142 | 7 | 15:00:12 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
