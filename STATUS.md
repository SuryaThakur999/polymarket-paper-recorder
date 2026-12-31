# Recorder status

Shift `20261230T1906-52819810650`, updated 2026-12-31 00:38:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 57,814 events, 5,974 book snapshots, 43 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,914 | 2 | 00:37:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 345 | 5 | 00:34:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,694 | 2 | 00:38:31 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,246 | 0 | 00:38:30 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,217 | 0 | 00:37:57 |
| Anthropic announces its own chip before 2028? | $100 | 20,070 | 0 | 00:38:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,358 | 0 | 00:38:35 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,617 | 0 | 00:38:20 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,353 | 34 | 00:38:32 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
