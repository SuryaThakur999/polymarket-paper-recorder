# Recorder status

Shift `20261210T0851-48508623101`, updated 2026-12-10 14:36:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 53,856 events, 6,266 book snapshots, 74 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 832 | 0 | 14:36:38 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 602 | 0 | 14:34:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,851 | 32 | 14:36:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 13,864 | 4 | 14:36:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,973 | 0 | 14:36:09 |
| Anthropic announces its own chip before 2028? | $100 | 3,795 | 0 | 14:36:08 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,079 | 30 | 14:36:11 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 12,563 | 0 | 14:36:18 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,297 | 8 | 14:36:11 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
