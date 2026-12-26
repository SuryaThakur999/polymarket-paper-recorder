# Recorder status

Shift `20261225T2219-51856450915`, updated 2026-12-26 01:05:27 UTC. Paper only, public data, no keys, no orders.

This shift so far: 31,221 events, 2,998 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,004 | 0 | 01:05:15 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 180 | 3 | 01:04:17 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,601 | 0 | 01:05:19 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 829 | 0 | 01:04:45 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,359 | 0 | 01:05:26 |
| Anthropic announces its own chip before 2028? | $100 | 12,755 | 0 | 01:05:25 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,150 | 0 | 01:05:28 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,275 | 0 | 01:05:21 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,069 | 8 | 01:04:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
