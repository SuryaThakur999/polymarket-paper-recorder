# Recorder status

Shift `20261231T1226-52964305908`, updated 2026-12-31 15:12:08 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,403 events, 3,018 book snapshots, 79 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,079 | 0 | 15:12:03 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,402 | 3 | 15:12:03 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,183 | 5 | 15:12:05 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,518 | 0 | 15:11:50 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,337 | 0 | 15:12:05 |
| Anthropic announces its own chip before 2028? | $100 | 10,835 | 0 | 15:12:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,281 | 71 | 15:12:07 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 730 | 0 | 15:12:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,038 | 0 | 15:12:07 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
