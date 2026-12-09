# Recorder status

Shift `20261209T0204-48210091170`, updated 2026-12-09 06:50:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,261 events, 5,160 book snapshots, 30 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,241 | 2 | 06:50:35 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 841 | 0 | 06:50:28 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,804 | 0 | 06:50:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,067 | 3 | 06:50:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 9,313 | 0 | 06:50:33 |
| Anthropic announces its own chip before 2028? | $100 | 3,363 | 2 | 06:50:28 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,574 | 16 | 06:50:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,940 | 7 | 06:50:19 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,118 | 0 | 06:50:09 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
