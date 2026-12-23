# Recorder status

Shift `20261223T0205-51224549213`, updated 2026-12-23 07:36:49 UTC. Paper only, public data, no keys, no orders.

This shift so far: 78,160 events, 6,018 book snapshots, 12 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,396 | 0 | 07:34:59 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 18,087 | 5 | 07:36:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,766 | 0 | 07:36:47 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,930 | 5 | 07:36:48 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,185 | 0 | 07:36:45 |
| Anthropic announces its own chip before 2028? | $100 | 13,541 | 2 | 07:36:49 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,927 | 0 | 07:36:44 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,035 | 0 | 07:36:47 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,293 | 0 | 07:36:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
