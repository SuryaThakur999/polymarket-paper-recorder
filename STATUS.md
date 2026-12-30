# Recorder status

Shift `20261230T0002-52642031424`, updated 2026-12-30 01:33:29 UTC. Paper only, public data, no keys, no orders.

This shift so far: 14,846 events, 1,644 book snapshots, 12 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,372 | 0 | 01:33:05 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 185 | 0 | 01:33:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,038 | 1 | 01:33:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 724 | 0 | 01:32:53 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 123 | 0 | 01:33:20 |
| Anthropic announces its own chip before 2028? | $100 | 5,270 | 0 | 01:33:17 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,509 | 0 | 01:33:28 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 505 | 0 | 01:33:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,120 | 11 | 01:33:04 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
