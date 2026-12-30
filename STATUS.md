# Recorder status

Shift `20261230T0121-52653781044`, updated 2026-12-30 07:07:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 52,614 events, 6,214 book snapshots, 32 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,663 | 0 | 07:06:02 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 468 | 0 | 07:04:27 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,331 | 0 | 07:06:35 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,378 | 0 | 07:06:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 547 | 0 | 06:51:52 |
| Anthropic announces its own chip before 2028? | $100 | 16,392 | 0 | 07:06:56 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 13,577 | 2 | 07:07:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,472 | 0 | 07:06:39 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,786 | 30 | 07:06:58 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
