# Recorder status

Shift `20261210T0418-48470950826`, updated 2026-12-10 10:03:50 UTC. Paper only, public data, no keys, no orders.

This shift so far: 33,117 events, 6,248 book snapshots, 21 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,516 | 2 | 10:03:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 562 | 1 | 10:03:32 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,142 | 2 | 10:02:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,116 | 14 | 10:02:34 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,712 | 0 | 10:01:59 |
| Anthropic announces its own chip before 2028? | $100 | 4,578 | 0 | 10:03:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,595 | 0 | 10:03:38 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,910 | 0 | 10:01:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,986 | 2 | 10:03:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
