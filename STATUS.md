# Recorder status

Shift `20261224T0023-51472491972`, updated 2026-12-24 06:09:49 UTC. Paper only, public data, no keys, no orders.

This shift so far: 92,414 events, 6,198 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 10,262 | 0 | 06:09:39 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 19,123 | 1 | 06:06:26 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,263 | 0 | 06:09:40 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,883 | 2 | 06:09:01 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,352 | 0 | 06:09:34 |
| Anthropic announces its own chip before 2028? | $100 | 15,200 | 2 | 06:09:16 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,777 | 3 | 06:09:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,240 | 0 | 06:09:03 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,314 | 0 | 06:09:32 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
