# Recorder status

Shift `20261230T0002-52642038623`, updated 2026-12-30 05:34:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 51,575 events, 5,948 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,566 | 0 | 05:33:58 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 491 | 0 | 05:30:16 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,948 | 1 | 05:34:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,000 | 0 | 05:33:58 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 599 | 0 | 05:32:54 |
| Anthropic announces its own chip before 2028? | $100 | 17,462 | 0 | 05:34:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,758 | 2 | 05:34:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,444 | 0 | 05:33:54 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,307 | 37 | 05:34:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
