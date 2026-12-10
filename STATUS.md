# Recorder status

Shift `20261210T0851-48508623101`, updated 2026-12-10 13:22:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 43,511 events, 4,946 book snapshots, 68 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 650 | 0 | 13:22:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 462 | 0 | 13:21:41 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,159 | 30 | 13:22:16 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 10,215 | 4 | 13:22:22 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,841 | 0 | 13:22:05 |
| Anthropic announces its own chip before 2028? | $100 | 3,098 | 0 | 13:21:38 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,536 | 26 | 13:22:17 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,883 | 0 | 13:12:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,667 | 8 | 13:21:55 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
