# Recorder status

Shift `20261225T0603-51736353938`, updated 2026-12-25 10:05:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 71,850 events, 4,310 book snapshots, 12 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 17,184 | 0 | 10:04:55 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 301 | 0 | 10:04:48 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,254 | 0 | 10:05:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,011 | 6 | 10:04:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,527 | 0 | 10:04:48 |
| Anthropic announces its own chip before 2028? | $100 | 17,795 | 6 | 10:04:57 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,250 | 0 | 10:04:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,297 | 0 | 10:04:51 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,231 | 0 | 10:04:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
