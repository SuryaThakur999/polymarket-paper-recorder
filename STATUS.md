# Recorder status

Shift `20261230T0002-52642038623`, updated 2026-12-30 02:03:26 UTC. Paper only, public data, no keys, no orders.

This shift so far: 19,018 events, 2,186 book snapshots, 15 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,655 | 0 | 02:03:02 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 221 | 0 | 02:00:08 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,792 | 1 | 02:03:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 844 | 0 | 02:03:24 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 172 | 0 | 02:03:25 |
| Anthropic announces its own chip before 2028? | $100 | 6,776 | 0 | 02:03:19 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,429 | 2 | 02:03:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 638 | 0 | 02:02:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,491 | 12 | 02:03:21 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
