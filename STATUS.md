# Recorder status

Shift `20261210T0929-48515022146`, updated 2026-12-10 13:15:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 37,533 events, 4,150 book snapshots, 65 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 534 | 0 | 13:14:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 394 | 0 | 13:14:13 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,555 | 30 | 13:15:02 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,053 | 3 | 13:15:04 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,844 | 0 | 13:14:12 |
| Anthropic announces its own chip before 2028? | $100 | 2,686 | 0 | 13:15:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,068 | 24 | 13:14:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,248 | 0 | 13:12:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,151 | 8 | 13:15:07 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
