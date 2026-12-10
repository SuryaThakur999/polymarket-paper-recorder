# Recorder status

Shift `20261210T0929-48515022146`, updated 2026-12-10 12:45:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 32,466 events, 3,604 book snapshots, 59 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 466 | 0 | 12:43:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 336 | 0 | 12:44:49 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,997 | 30 | 12:44:29 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,047 | 3 | 12:45:01 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,206 | 0 | 12:44:54 |
| Anthropic announces its own chip before 2028? | $100 | 2,418 | 0 | 12:44:42 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,030 | 18 | 12:44:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,069 | 0 | 12:41:40 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,897 | 8 | 12:44:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
