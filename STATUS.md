# Recorder status

Shift `20261209T1859-48380363572`, updated 2026-12-10 00:15:06 UTC. Paper only, public data, no keys, no orders.

This shift so far: 34,456 events, 5,718 book snapshots, 49 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,806 | 0 | 00:15:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 677 | 18 | 00:14:22 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,775 | 14 | 00:14:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,669 | 13 | 00:15:06 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,136 | 0 | 00:15:05 |
| Anthropic announces its own chip before 2028? | $100 | 4,526 | 0 | 00:14:55 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,801 | 2 | 00:15:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,736 | 0 | 00:13:34 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,330 | 2 | 00:14:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
