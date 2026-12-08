# Recorder status

Shift `20261207T2141-47925635701`, updated 2026-12-08 00:56:38 UTC. Paper only, public data, no keys, no orders.

This shift so far: 13,867 events, 3,532 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 50 | 0 | 23:57:58 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 29 | 0 | 00:03:34 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 377 | 0 | 00:56:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 153 | 0 | 00:39:19 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,123 | 0 | 00:56:35 |
| Anthropic announces its own chip before 2028? | $100 | 2,078 | 0 | 00:55:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,012 | 0 | 00:56:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 84 | 0 | 00:39:51 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,961 | 4 | 00:56:38 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
