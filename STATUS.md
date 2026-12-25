# Recorder status

Shift `20261225T2219-51856450915`, updated 2026-12-25 23:20:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 11,248 events, 1,106 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 587 | 0 | 23:19:54 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 35 | 1 | 23:12:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,406 | 0 | 23:20:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 420 | 0 | 23:19:48 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 933 | 0 | 23:20:10 |
| Anthropic announces its own chip before 2028? | $100 | 4,129 | 0 | 23:20:12 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,183 | 0 | 23:20:10 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 140 | 0 | 23:19:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,415 | 4 | 23:20:07 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
