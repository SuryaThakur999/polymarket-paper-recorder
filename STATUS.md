# Recorder status

Shift `20261230T0002-52642038623`, updated 2026-12-30 03:33:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 33,348 events, 3,806 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,332 | 0 | 03:32:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 308 | 0 | 03:29:41 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,787 | 1 | 03:33:41 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,163 | 0 | 03:33:44 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 286 | 0 | 03:33:43 |
| Anthropic announces its own chip before 2028? | $100 | 12,360 | 0 | 03:33:39 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,834 | 2 | 03:33:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 898 | 0 | 03:32:43 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,381 | 37 | 03:33:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
