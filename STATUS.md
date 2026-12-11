# Recorder status

Shift `20261210T2240-48664785924`, updated 2026-12-11 01:11:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 17,040 events, 2,744 book snapshots, 12 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 291 | 0 | 01:09:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,673 | 0 | 01:10:17 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,469 | 0 | 01:11:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,661 | 1 | 01:08:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,256 | 0 | 01:11:08 |
| Anthropic announces its own chip before 2028? | $100 | 1,461 | 0 | 01:11:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,820 | 5 | 01:11:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,790 | 2 | 01:10:43 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,619 | 4 | 01:10:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
