# Recorder status

Shift `20261216T1424-49819038894`, updated 2026-12-16 20:09:38 UTC. Paper only, public data, no keys, no orders.

This shift so far: 48,111 events, 6,296 book snapshots, 22 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,312 | 0 | 20:09:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,119 | 5 | 20:09:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,864 | 0 | 20:05:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,963 | 0 | 20:08:51 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 11,996 | 0 | 20:09:20 |
| Anthropic announces its own chip before 2028? | $100 | 7,483 | 2 | 20:09:28 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,076 | 15 | 20:09:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,432 | 0 | 20:09:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,866 | 0 | 20:09:14 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
