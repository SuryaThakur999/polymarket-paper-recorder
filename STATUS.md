# Recorder status

Shift `20261223T1115-51318418396`, updated 2026-12-23 14:01:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 43,317 events, 3,030 book snapshots, 6 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,851 | 0 | 14:00:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 8,145 | 0 | 14:01:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,588 | 0 | 14:01:08 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,606 | 0 | 14:00:49 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,442 | 0 | 14:00:57 |
| Anthropic announces its own chip before 2028? | $100 | 3,582 | 0 | 14:01:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,220 | 0 | 14:00:41 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 104 | 0 | 13:51:06 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,779 | 6 | 14:00:59 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
