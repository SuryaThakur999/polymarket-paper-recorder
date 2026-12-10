# Recorder status

Shift `20261210T0929-48515022146`, updated 2026-12-10 10:29:39 UTC. Paper only, public data, no keys, no orders.

This shift so far: 8,380 events, 1,100 book snapshots, 3 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 140 | 0 | 10:27:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 111 | 0 | 10:25:40 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 737 | 0 | 10:29:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 865 | 3 | 10:29:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,064 | 0 | 10:29:37 |
| Anthropic announces its own chip before 2028? | $100 | 897 | 0 | 10:29:15 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 655 | 0 | 10:29:22 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,433 | 0 | 10:29:03 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 478 | 0 | 10:29:12 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
