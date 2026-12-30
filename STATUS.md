# Recorder status

Shift `20261230T0121-52653781044`, updated 2026-12-30 02:22:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 9,182 events, 1,118 book snapshots, 30 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 454 | 0 | 02:21:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 77 | 0 | 02:20:18 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,619 | 0 | 02:21:53 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 248 | 0 | 02:22:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 96 | 0 | 02:21:50 |
| Anthropic announces its own chip before 2028? | $100 | 3,289 | 0 | 02:22:08 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,832 | 2 | 02:22:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 274 | 0 | 02:21:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,293 | 28 | 02:22:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
