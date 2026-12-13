# Recorder status

Shift `20261213T0108-49049425032`, updated 2026-12-13 02:53:41 UTC. Paper only, public data, no keys, no orders.

This shift so far: 19,900 events, 1,918 book snapshots, 20 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,377 | 0 | 02:53:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 991 | 0 | 02:53:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,624 | 0 | 02:53:33 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,522 | 0 | 02:53:02 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,799 | 0 | 02:53:36 |
| Anthropic announces its own chip before 2028? | $100 | 3,910 | 0 | 02:53:22 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,380 | 2 | 02:53:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 508 | 7 | 02:53:33 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,789 | 11 | 02:53:39 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
