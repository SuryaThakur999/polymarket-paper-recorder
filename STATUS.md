# Recorder status

Shift `20261217T1643-50104591763`, updated 2026-12-17 20:00:02 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,095 events, 3,542 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,487 | 0 | 19:59:53 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,672 | 0 | 19:59:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,377 | 0 | 19:59:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,620 | 18 | 19:59:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,282 | 0 | 20:00:02 |
| Anthropic announces its own chip before 2028? | $100 | 2,211 | 0 | 19:59:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,282 | 0 | 20:00:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,323 | 0 | 19:59:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,841 | 22 | 19:59:58 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
