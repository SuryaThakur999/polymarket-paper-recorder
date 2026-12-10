# Recorder status

Shift `20261210T0418-48470941865`, updated 2026-12-10 08:19:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 21,944 events, 4,318 book snapshots, 17 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,186 | 2 | 08:18:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 355 | 1 | 08:17:48 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,885 | 2 | 08:17:48 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,263 | 10 | 08:19:03 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,581 | 0 | 08:19:03 |
| Anthropic announces its own chip before 2028? | $100 | 3,444 | 0 | 08:18:57 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,632 | 0 | 08:18:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 482 | 0 | 08:14:31 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,116 | 2 | 08:18:55 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
