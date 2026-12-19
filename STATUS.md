# Recorder status

Shift `20261219T1907-50527708360`, updated 2026-12-19 20:38:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 21,003 events, 1,658 book snapshots, 24 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,712 | 0 | 20:38:09 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,543 | 0 | 20:38:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,544 | 0 | 20:38:02 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 953 | 0 | 20:38:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 868 | 0 | 20:38:01 |
| Anthropic announces its own chip before 2028? | $100 | 1,713 | 0 | 20:37:45 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,541 | 0 | 20:38:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,284 | 0 | 20:37:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,845 | 24 | 20:37:59 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
