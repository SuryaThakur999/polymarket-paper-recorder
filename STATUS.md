# Recorder status

Shift `20261213T1108-49102060863`, updated 2026-12-13 16:39:43 UTC. Paper only, public data, no keys, no orders.

This shift so far: 49,753 events, 5,978 book snapshots, 56 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,837 | 0 | 16:39:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,776 | 0 | 16:36:33 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,608 | 40 | 16:38:48 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 269 | 0 | 16:28:43 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 11,406 | 2 | 16:39:42 |
| Anthropic announces its own chip before 2028? | $100 | 3,448 | 8 | 16:39:22 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,830 | 0 | 16:39:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,587 | 0 | 16:39:38 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,992 | 6 | 16:39:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
