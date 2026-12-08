# Recorder status

Shift `20261208T0633-48003223451`, updated 2026-12-08 12:19:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 28,670 events, 6,348 book snapshots, 52 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 904 | 4 | 12:18:54 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 390 | 0 | 12:18:49 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,906 | 0 | 12:18:33 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,847 | 8 | 12:18:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,595 | 0 | 12:18:35 |
| Anthropic announces its own chip before 2028? | $100 | 3,156 | 2 | 12:19:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,286 | 11 | 12:18:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,926 | 8 | 12:13:38 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,660 | 19 | 12:18:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
