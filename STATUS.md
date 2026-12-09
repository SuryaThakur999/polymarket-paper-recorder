# Recorder status

Shift `20261209T0205-48210101490`, updated 2026-12-09 03:35:18 UTC. Paper only, public data, no keys, no orders.

This shift so far: 7,454 events, 1,644 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 395 | 0 | 03:35:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 245 | 0 | 03:34:03 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 541 | 0 | 03:34:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 22 | 2 | 03:07:56 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,279 | 0 | 03:35:13 |
| Anthropic announces its own chip before 2028? | $100 | 1,122 | 2 | 03:35:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,018 | 0 | 03:34:57 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,652 | 3 | 03:31:39 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 180 | 0 | 03:30:29 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
