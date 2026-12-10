# Recorder status

Shift `20261210T0929-48515022146`, updated 2026-12-10 12:30:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,485 events, 3,352 book snapshots, 59 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 440 | 0 | 12:29:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 320 | 0 | 12:29:52 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,863 | 30 | 12:29:29 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,040 | 3 | 12:29:56 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,869 | 0 | 12:29:50 |
| Anthropic announces its own chip before 2028? | $100 | 2,301 | 0 | 12:29:55 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,798 | 18 | 12:29:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,067 | 0 | 12:16:57 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,787 | 8 | 12:29:11 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
