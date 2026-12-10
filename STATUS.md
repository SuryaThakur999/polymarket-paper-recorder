# Recorder status

Shift `20261210T0418-48470950826`, updated 2026-12-10 07:04:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 15,853 events, 3,004 book snapshots, 17 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 871 | 2 | 07:03:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 256 | 1 | 07:02:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,138 | 2 | 07:02:55 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,322 | 10 | 07:03:18 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,961 | 0 | 07:04:00 |
| Anthropic announces its own chip before 2028? | $100 | 2,447 | 0 | 07:03:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,175 | 0 | 07:03:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 151 | 0 | 07:00:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,532 | 2 | 07:04:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
