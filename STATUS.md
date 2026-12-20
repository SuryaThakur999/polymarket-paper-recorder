# Recorder status

Shift `20261220T1017-50612398032`, updated 2026-12-20 14:19:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 74,515 events, 4,360 book snapshots, 7 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 13,338 | 5 | 14:18:55 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,488 | 0 | 14:18:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,743 | 0 | 14:18:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,769 | 0 | 14:19:01 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,897 | 2 | 14:18:49 |
| Anthropic announces its own chip before 2028? | $100 | 6,283 | 0 | 14:19:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,114 | 0 | 14:18:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,572 | 0 | 14:17:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,311 | 0 | 14:18:59 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
