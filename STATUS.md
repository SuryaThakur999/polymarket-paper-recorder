# Recorder status

Shift `20261222T1229-51057532491`, updated 2026-12-22 14:00:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 34,133 events, 1,684 book snapshots, 29 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,353 | 0 | 14:00:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,911 | 0 | 14:00:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,268 | 0 | 13:59:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,973 | 29 | 13:59:50 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,967 | 0 | 14:00:07 |
| Anthropic announces its own chip before 2028? | $100 | 4,528 | 0 | 14:00:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,083 | 0 | 14:00:03 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,444 | 0 | 14:00:02 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,606 | 0 | 13:59:58 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
