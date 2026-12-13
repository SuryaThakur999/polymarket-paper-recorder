# Recorder status

Shift `20261213T0108-49049425032`, updated 2026-12-13 05:09:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,834 events, 4,408 book snapshots, 98 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,625 | 0 | 05:08:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,991 | 0 | 05:08:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,427 | 0 | 05:08:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,841 | 0 | 05:06:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,544 | 0 | 05:09:01 |
| Anthropic announces its own chip before 2028? | $100 | 7,020 | 72 | 05:07:45 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,597 | 2 | 05:08:43 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,553 | 9 | 05:08:46 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,236 | 15 | 05:08:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
