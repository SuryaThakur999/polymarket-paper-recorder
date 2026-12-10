# Recorder status

Shift `20261210T0851-48508623101`, updated 2026-12-10 12:37:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 35,753 events, 4,128 book snapshots, 60 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 550 | 0 | 12:35:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 368 | 0 | 12:34:51 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,456 | 30 | 12:36:22 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,667 | 4 | 12:37:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,872 | 0 | 12:37:02 |
| Anthropic announces its own chip before 2028? | $100 | 2,706 | 0 | 12:36:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,259 | 18 | 12:37:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,702 | 0 | 12:16:57 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,173 | 8 | 12:36:36 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
