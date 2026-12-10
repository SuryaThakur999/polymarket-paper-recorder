# Recorder status

Shift `20261210T0929-48515022146`, updated 2026-12-10 13:00:06 UTC. Paper only, public data, no keys, no orders.

This shift so far: 34,055 events, 3,874 book snapshots, 59 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 500 | 0 | 13:00:05 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 352 | 0 | 12:59:12 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,090 | 30 | 12:59:34 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,532 | 3 | 12:59:56 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,552 | 0 | 13:00:02 |
| Anthropic announces its own chip before 2028? | $100 | 2,563 | 0 | 12:59:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,330 | 18 | 12:59:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,154 | 0 | 12:56:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,982 | 8 | 13:00:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
