# Recorder status

Shift `20261210T0929-48515022146`, updated 2026-12-10 14:15:21 UTC. Paper only, public data, no keys, no orders.

This shift so far: 47,187 events, 5,236 book snapshots, 71 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 700 | 0 | 14:15:15 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 478 | 0 | 14:15:15 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,081 | 30 | 14:15:20 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 12,593 | 3 | 14:15:19 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,223 | 0 | 14:14:39 |
| Anthropic announces its own chip before 2028? | $100 | 3,265 | 0 | 14:14:57 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,546 | 30 | 14:15:17 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,541 | 0 | 14:15:21 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,764 | 8 | 14:15:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
