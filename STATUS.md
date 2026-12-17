# Recorder status

Shift `20261217T0633-49992903926`, updated 2026-12-17 10:04:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,765 events, 3,838 book snapshots, 36 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,358 | 0 | 10:04:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,390 | 0 | 10:04:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,235 | 0 | 10:03:48 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,323 | 0 | 10:03:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,947 | 14 | 10:03:48 |
| Anthropic announces its own chip before 2028? | $100 | 3,997 | 0 | 10:04:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,017 | 22 | 10:04:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,861 | 0 | 10:03:29 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,637 | 0 | 10:03:42 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
