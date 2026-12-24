# Recorder status

Shift `20261223T2234-51454382172`, updated 2026-12-24 00:50:16 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,042 events, 2,440 book snapshots, 18 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,008 | 0 | 00:49:14 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 12,162 | 14 | 00:50:11 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,651 | 0 | 00:50:13 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 742 | 0 | 00:49:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,145 | 0 | 00:50:12 |
| Anthropic announces its own chip before 2028? | $100 | 4,977 | 2 | 00:50:12 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,006 | 2 | 00:49:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,307 | 0 | 00:50:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,044 | 0 | 00:50:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
