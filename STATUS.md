# Recorder status

Shift `20261225T1120-51776943110`, updated 2026-12-25 16:07:19 UTC. Paper only, public data, no keys, no orders.

This shift so far: 86,760 events, 5,152 book snapshots, 44 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 17,181 | 0 | 16:06:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 459 | 0 | 16:05:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,841 | 0 | 16:06:46 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,020 | 0 | 16:06:54 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,513 | 0 | 16:07:09 |
| Anthropic announces its own chip before 2028? | $100 | 25,655 | 0 | 16:07:20 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,394 | 0 | 16:07:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,107 | 0 | 16:07:20 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,594 | 44 | 16:06:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
