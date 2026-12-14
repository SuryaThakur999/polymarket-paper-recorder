# Recorder status

Shift `20261214T0714-49233416760`, updated 2026-12-14 12:14:58 UTC. Paper only, public data, no keys, no orders.

This shift so far: 25,244 events, 5,498 book snapshots, 16 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,895 | 0 | 12:14:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,228 | 14 | 12:14:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,747 | 0 | 12:14:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,264 | 0 | 12:14:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,755 | 0 | 12:13:21 |
| Anthropic announces its own chip before 2028? | $100 | 3,837 | 2 | 12:14:40 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,255 | 0 | 12:14:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,117 | 0 | 12:12:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,146 | 0 | 12:14:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
