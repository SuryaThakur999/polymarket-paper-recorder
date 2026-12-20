# Recorder status

Shift `20261220T0503-50583890356`, updated 2026-12-20 08:49:28 UTC. Paper only, public data, no keys, no orders.

This shift so far: 60,577 events, 4,110 book snapshots, 8 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,831 | 0 | 08:49:19 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,693 | 0 | 08:48:28 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,548 | 2 | 08:49:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,664 | 0 | 08:49:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,471 | 0 | 08:49:21 |
| Anthropic announces its own chip before 2028? | $100 | 4,589 | 4 | 08:49:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,331 | 0 | 08:49:27 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,885 | 2 | 08:49:20 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,565 | 0 | 08:49:21 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
