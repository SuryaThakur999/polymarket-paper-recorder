# Recorder status

Shift `20261207T2314-47942416821`, updated 2026-12-08 01:15:11 UTC. Paper only, public data, no keys, no orders.

This shift so far: 12,177 events, 2,190 book snapshots, 12 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 21 | 0 | 23:57:58 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 20 | 0 | 01:05:04 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 338 | 0 | 01:14:19 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 96 | 0 | 00:39:19 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,061 | 0 | 01:15:04 |
| Anthropic announces its own chip before 2028? | $100 | 1,227 | 0 | 01:15:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,910 | 0 | 01:15:07 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 64 | 0 | 00:39:51 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,440 | 12 | 01:15:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
