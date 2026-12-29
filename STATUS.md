# Recorder status

Shift `20261229T1803-52581323628`, updated 2026-12-29 21:50:43 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,883 events, 4,048 book snapshots, 35 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,752 | 1 | 21:50:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 383 | 0 | 21:50:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,750 | 8 | 21:50:18 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,679 | 0 | 21:50:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,271 | 0 | 21:50:27 |
| Anthropic announces its own chip before 2028? | $100 | 14,512 | 0 | 21:50:41 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,562 | 0 | 21:50:36 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 905 | 0 | 21:50:18 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,069 | 26 | 21:50:41 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
