# Recorder status

Shift `20261231T0625-52915599238`, updated 2026-12-31 10:41:59 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,318 events, 4,648 book snapshots, 7 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,215 | 0 | 10:41:09 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,477 | 0 | 10:39:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,002 | 0 | 10:41:47 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,706 | 0 | 10:41:54 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,154 | 0 | 10:41:45 |
| Anthropic announces its own chip before 2028? | $100 | 11,408 | 0 | 10:41:39 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,834 | 0 | 10:41:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,179 | 0 | 10:41:55 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,343 | 7 | 10:41:46 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
