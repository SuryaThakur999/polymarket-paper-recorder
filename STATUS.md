# Recorder status

Shift `20261229T1327-52530541586`, updated 2026-12-29 14:13:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 10,640 events, 864 book snapshots, 2 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,467 | 0 | 14:13:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 96 | 0 | 14:12:50 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 604 | 1 | 14:12:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 419 | 0 | 14:12:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 175 | 0 | 14:12:50 |
| Anthropic announces its own chip before 2028? | $100 | 3,630 | 0 | 14:12:59 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,133 | 0 | 14:13:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 66 | 0 | 14:12:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,050 | 1 | 14:13:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
