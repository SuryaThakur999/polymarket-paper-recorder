# Recorder status

Shift `20261225T1120-51776943110`, updated 2026-12-25 14:22:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 57,061 events, 3,254 book snapshots, 33 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 10,678 | 0 | 14:21:58 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 210 | 0 | 14:19:19 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,127 | 0 | 14:21:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 975 | 0 | 14:21:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 989 | 0 | 14:21:48 |
| Anthropic announces its own chip before 2028? | $100 | 17,562 | 0 | 14:22:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,497 | 0 | 14:21:50 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,437 | 0 | 14:22:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,587 | 33 | 14:21:14 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
