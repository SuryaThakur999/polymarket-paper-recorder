# Recorder status

Shift `20261230T0002-52642038623`, updated 2026-12-30 05:19:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 48,559 events, 5,678 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,370 | 0 | 05:18:54 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 477 | 0 | 05:13:20 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,331 | 1 | 05:18:55 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,762 | 0 | 05:18:47 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 566 | 0 | 05:13:24 |
| Anthropic announces its own chip before 2028? | $100 | 16,834 | 0 | 05:19:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,927 | 2 | 05:19:03 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,354 | 0 | 05:18:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,940 | 37 | 05:19:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
