# Recorder status

Shift `20261213T0108-49049425032`, updated 2026-12-13 05:54:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 50,800 events, 5,206 book snapshots, 106 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,484 | 0 | 05:53:56 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,341 | 0 | 05:54:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,037 | 0 | 05:54:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,494 | 0 | 05:53:43 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,597 | 0 | 05:54:06 |
| Anthropic announces its own chip before 2028? | $100 | 7,204 | 72 | 05:53:06 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,299 | 8 | 05:54:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,795 | 9 | 05:54:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,549 | 17 | 05:53:48 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
