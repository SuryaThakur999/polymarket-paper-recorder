# Recorder status

Shift `20261208T2145-48168778642`, updated 2026-12-09 03:01:29 UTC. Paper only, public data, no keys, no orders.

This shift so far: 28,812 events, 5,704 book snapshots, 49 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 919 | 0 | 03:00:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,079 | 0 | 03:00:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,763 | 10 | 03:00:54 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,779 | 20 | 02:59:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,688 | 5 | 03:01:26 |
| Anthropic announces its own chip before 2028? | $100 | 4,407 | 2 | 03:01:14 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,622 | 0 | 03:01:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,491 | 10 | 03:01:18 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,064 | 2 | 03:00:46 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
