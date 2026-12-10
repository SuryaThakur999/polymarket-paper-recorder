# Recorder status

Shift `20261210T0929-48515022146`, updated 2026-12-10 11:29:50 UTC. Paper only, public data, no keys, no orders.

This shift so far: 22,100 events, 2,254 book snapshots, 40 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 275 | 0 | 11:29:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 210 | 0 | 11:29:40 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,434 | 30 | 11:28:54 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,659 | 3 | 11:29:49 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,544 | 0 | 11:29:49 |
| Anthropic announces its own chip before 2028? | $100 | 1,585 | 0 | 11:28:57 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,500 | 1 | 11:29:50 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 10,721 | 0 | 11:29:42 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,173 | 6 | 11:29:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
