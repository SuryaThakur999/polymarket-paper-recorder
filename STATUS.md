# Recorder status

Shift `20261219T0515-50447771108`, updated 2026-12-19 10:01:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 86,414 events, 5,222 book snapshots, 2 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 12,711 | 0 | 10:01:12 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 14,614 | 0 | 10:01:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 24,737 | 0 | 10:01:12 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,636 | 2 | 10:01:12 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,900 | 0 | 10:01:12 |
| Anthropic announces its own chip before 2028? | $100 | 6,551 | 0 | 10:01:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,426 | 0 | 10:01:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,357 | 0 | 10:01:06 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,482 | 0 | 10:00:28 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
