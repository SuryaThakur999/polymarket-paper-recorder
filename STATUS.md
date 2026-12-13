# Recorder status

Shift `20261212T2000-49019502572`, updated 2026-12-13 01:31:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 72,463 events, 6,016 book snapshots, 75 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,814 | 0 | 01:31:10 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,032 | 0 | 01:31:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 15,273 | 0 | 01:31:12 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,921 | 0 | 01:30:42 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,575 | 0 | 01:29:44 |
| Anthropic announces its own chip before 2028? | $100 | 8,643 | 0 | 01:31:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,319 | 20 | 01:30:50 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,049 | 16 | 01:31:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,837 | 39 | 01:31:09 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
