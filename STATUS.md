# Recorder status

Shift `20261227T0512-52061211831`, updated 2026-12-27 10:15:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 72,796 events, 5,444 book snapshots, 33 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 12,122 | 0 | 10:14:58 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,133 | 0 | 10:14:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,167 | 0 | 10:14:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,371 | 4 | 10:14:33 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 548 | 0 | 10:13:25 |
| Anthropic announces its own chip before 2028? | $100 | 14,075 | 0 | 10:14:50 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,351 | 27 | 10:15:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,825 | 0 | 10:15:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 12,216 | 2 | 10:14:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
