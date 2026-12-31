# Recorder status

Shift `20261231T0625-52915599238`, updated 2026-12-31 11:57:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 70,726 events, 5,988 book snapshots, 23 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,879 | 0 | 11:56:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,858 | 0 | 11:57:08 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 26,341 | 16 | 11:57:08 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,603 | 0 | 11:56:49 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,763 | 0 | 11:57:00 |
| Anthropic announces its own chip before 2028? | $100 | 14,961 | 0 | 11:57:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,627 | 0 | 11:57:11 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,382 | 0 | 11:56:50 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,312 | 7 | 11:57:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
