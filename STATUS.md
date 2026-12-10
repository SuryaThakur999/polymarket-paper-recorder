# Recorder status

Shift `20261210T0929-48515022146`, updated 2026-12-10 15:00:29 UTC. Paper only, public data, no keys, no orders.

This shift so far: 51,947 events, 6,048 book snapshots, 73 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 774 | 0 | 14:58:39 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 575 | 0 | 14:48:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,603 | 32 | 15:00:19 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 13,367 | 3 | 15:00:27 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,536 | 0 | 15:00:25 |
| Anthropic announces its own chip before 2028? | $100 | 3,660 | 0 | 14:59:59 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,963 | 30 | 14:59:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 12,301 | 0 | 15:00:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,168 | 8 | 15:00:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
