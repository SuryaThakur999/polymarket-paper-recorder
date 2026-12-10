# Recorder status

Shift `20261210T0851-48508623101`, updated 2026-12-10 12:07:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 31,101 events, 3,586 book snapshots, 58 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 478 | 0 | 12:06:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 313 | 0 | 12:04:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,125 | 30 | 12:07:05 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,448 | 4 | 12:07:01 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,196 | 0 | 12:06:50 |
| Anthropic announces its own chip before 2028? | $100 | 2,321 | 0 | 12:07:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,787 | 16 | 12:07:08 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,650 | 0 | 12:05:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,783 | 8 | 12:06:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
