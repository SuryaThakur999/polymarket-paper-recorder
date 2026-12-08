# Recorder status

Shift `20261208T0633-48003223451`, updated 2026-12-08 11:34:41 UTC. Paper only, public data, no keys, no orders.

This shift so far: 24,369 events, 5,520 book snapshots, 52 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 762 | 4 | 11:34:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 248 | 0 | 11:34:31 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 637 | 0 | 11:34:34 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,830 | 8 | 11:26:51 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,708 | 0 | 11:33:51 |
| Anthropic announces its own chip before 2028? | $100 | 2,499 | 2 | 11:34:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,736 | 11 | 11:34:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,879 | 8 | 11:30:54 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,070 | 19 | 11:34:24 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
