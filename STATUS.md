# Recorder status

Shift `20261230T0002-52642031424`, updated 2026-12-30 01:03:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 10,235 events, 1,104 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,055 | 0 | 01:03:12 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 145 | 0 | 01:02:26 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,360 | 1 | 01:02:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 586 | 0 | 01:02:56 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 75 | 0 | 01:02:19 |
| Anthropic announces its own chip before 2028? | $100 | 3,484 | 0 | 01:03:20 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,603 | 0 | 01:03:03 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 315 | 0 | 01:03:22 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,612 | 10 | 01:03:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
