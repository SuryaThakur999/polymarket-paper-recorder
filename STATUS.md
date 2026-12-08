# Recorder status

Shift `20261207T2314-47942416821`, updated 2026-12-08 00:30:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 6,466 events, 1,370 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 21 | 0 | 23:57:58 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 12 | 0 | 00:03:34 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 234 | 0 | 00:29:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 94 | 0 | 23:58:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,798 | 0 | 00:30:01 |
| Anthropic announces its own chip before 2028? | $100 | 904 | 0 | 00:29:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,150 | 0 | 00:29:40 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 20 | 0 | 00:29:22 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,233 | 2 | 00:30:04 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
