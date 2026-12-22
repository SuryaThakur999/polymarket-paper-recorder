# Recorder status

Shift `20261222T0724-50999743247`, updated 2026-12-22 11:10:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 65,902 events, 4,102 book snapshots, 36 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,680 | 0 | 11:10:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10,514 | 0 | 11:10:40 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,015 | 0 | 11:10:29 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,306 | 9 | 11:09:56 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,687 | 0 | 11:10:44 |
| Anthropic announces its own chip before 2028? | $100 | 9,716 | 7 | 11:10:40 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 14,617 | 0 | 11:10:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 306 | 0 | 11:10:28 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,061 | 20 | 11:10:43 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
