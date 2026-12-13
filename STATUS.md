# Recorder status

Shift `20261212T2000-49019502572`, updated 2026-12-13 00:15:59 UTC. Paper only, public data, no keys, no orders.

This shift so far: 60,796 events, 4,658 book snapshots, 66 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,689 | 0 | 00:15:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,399 | 0 | 00:15:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,104 | 0 | 00:15:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,612 | 0 | 00:14:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,165 | 0 | 00:15:50 |
| Anthropic announces its own chip before 2028? | $100 | 6,152 | 0 | 00:15:42 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,252 | 18 | 00:15:56 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,333 | 16 | 00:15:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,090 | 32 | 00:15:07 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
