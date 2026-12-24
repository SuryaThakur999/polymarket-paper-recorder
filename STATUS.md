# Recorder status

Shift `20261223T2234-51454391220`, updated 2026-12-24 00:35:39 UTC. Paper only, public data, no keys, no orders.

This shift so far: 31,240 events, 2,186 book snapshots, 16 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,744 | 0 | 00:35:38 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10,249 | 14 | 00:34:22 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,873 | 0 | 00:35:40 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 626 | 0 | 00:35:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,945 | 0 | 00:35:14 |
| Anthropic announces its own chip before 2028? | $100 | 4,156 | 0 | 00:35:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,567 | 2 | 00:35:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,257 | 0 | 00:34:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,823 | 0 | 00:35:33 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
