# Recorder status

Shift `20261231T1754-53012253907`, updated 2026-12-31 20:41:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,973 events, 2,972 book snapshots, 13 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 908 | 0 | 20:40:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 16,692 | 0 | 20:40:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,988 | 0 | 20:40:55 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,022 | 0 | 20:40:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 857 | 0 | 20:41:10 |
| Anthropic announces its own chip before 2028? | $100 | 5,350 | 0 | 20:41:12 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,312 | 13 | 20:41:08 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,261 | 0 | 20:41:04 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,583 | 0 | 20:41:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
