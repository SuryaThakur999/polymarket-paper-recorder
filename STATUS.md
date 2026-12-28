# Recorder status

Shift `20261227T2306-52185675495`, updated 2026-12-28 00:08:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 12,167 events, 1,100 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 442 | 0 | 00:07:44 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 232 | 0 | 00:06:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,563 | 0 | 00:07:49 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 492 | 0 | 00:07:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 442 | 0 | 00:07:50 |
| Anthropic announces its own chip before 2028? | $100 | 1,720 | 3 | 00:07:56 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,813 | 1 | 00:08:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 245 | 1 | 00:07:30 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,218 | 0 | 00:08:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
