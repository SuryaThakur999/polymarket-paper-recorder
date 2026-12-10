# Recorder status

Shift `20261210T0851-48508623101`, updated 2026-12-10 11:52:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 29,333 events, 3,310 book snapshots, 51 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 439 | 0 | 11:51:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 291 | 0 | 11:52:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,973 | 30 | 11:51:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,981 | 4 | 11:51:38 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,927 | 0 | 11:52:05 |
| Anthropic announces its own chip before 2028? | $100 | 2,114 | 0 | 11:52:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,335 | 9 | 11:52:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,554 | 0 | 11:51:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,719 | 8 | 11:51:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
