# Recorder status

Shift `20261223T1115-51318418396`, updated 2026-12-23 14:16:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 46,945 events, 3,300 book snapshots, 6 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,944 | 0 | 14:13:38 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 8,755 | 0 | 14:16:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,020 | 0 | 14:16:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,705 | 0 | 14:15:39 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,690 | 0 | 14:16:11 |
| Anthropic announces its own chip before 2028? | $100 | 4,118 | 0 | 14:16:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,349 | 0 | 14:16:11 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 112 | 0 | 14:02:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,252 | 6 | 14:16:03 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
