# Recorder status

Shift `20261230T0002-52642031424`, updated 2026-12-30 02:33:39 UTC. Paper only, public data, no keys, no orders.

This shift so far: 24,309 events, 2,726 book snapshots, 39 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,742 | 0 | 02:33:13 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 265 | 0 | 02:31:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,754 | 1 | 02:33:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 962 | 0 | 02:33:33 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 221 | 0 | 02:33:39 |
| Anthropic announces its own chip before 2028? | $100 | 8,786 | 0 | 02:33:36 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,418 | 2 | 02:33:37 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 743 | 0 | 02:33:19 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,418 | 36 | 02:33:32 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
