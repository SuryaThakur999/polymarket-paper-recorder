# Recorder status

Shift `20261230T1907-52819802098`, updated 2026-12-30 21:23:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 25,053 events, 2,472 book snapshots, 32 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,234 | 0 | 21:22:55 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 22 | 0 | 21:18:19 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,838 | 0 | 21:23:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,917 | 0 | 21:22:57 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,182 | 0 | 21:22:38 |
| Anthropic announces its own chip before 2028? | $100 | 6,706 | 0 | 21:22:56 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,046 | 0 | 21:22:56 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 557 | 0 | 21:20:33 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,551 | 32 | 21:22:54 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
