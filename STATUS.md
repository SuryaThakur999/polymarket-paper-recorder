# Recorder status

Shift `20261212T2000-49019502572`, updated 2026-12-13 01:45:27 UTC. Paper only, public data, no keys, no orders.

This shift so far: 75,837 events, 6,272 book snapshots, 80 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,017 | 0 | 01:44:21 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,299 | 0 | 01:45:08 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 15,766 | 0 | 01:45:05 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,746 | 0 | 01:45:06 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,855 | 0 | 01:45:12 |
| Anthropic announces its own chip before 2028? | $100 | 9,289 | 0 | 01:45:12 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,632 | 20 | 01:45:17 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,077 | 16 | 01:45:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 12,156 | 44 | 01:44:27 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
