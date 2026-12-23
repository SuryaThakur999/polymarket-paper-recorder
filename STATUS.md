# Recorder status

Shift `20261222T2051-51166787414`, updated 2026-12-23 00:07:57 UTC. Paper only, public data, no keys, no orders.

This shift so far: 52,191 events, 3,562 book snapshots, 64 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,620 | 0 | 00:07:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,365 | 0 | 00:07:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,527 | 0 | 00:07:14 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,216 | 42 | 00:07:27 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,498 | 0 | 00:07:25 |
| Anthropic announces its own chip before 2028? | $100 | 10,398 | 2 | 00:07:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,544 | 0 | 00:07:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 190 | 0 | 00:06:52 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,833 | 20 | 00:07:54 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
