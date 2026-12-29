# Recorder status

Shift `20261229T1327-52530541586`, updated 2026-12-29 16:43:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,630 events, 3,588 book snapshots, 10 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,291 | 6 | 16:43:16 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 434 | 0 | 16:42:51 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,305 | 1 | 16:43:30 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,089 | 0 | 16:43:34 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 850 | 0 | 16:43:29 |
| Anthropic announces its own chip before 2028? | $100 | 11,902 | 0 | 16:43:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,845 | 0 | 16:43:35 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 440 | 2 | 16:41:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,474 | 1 | 16:43:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
