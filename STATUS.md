# Recorder status

Shift `20261225T1120-51776943110`, updated 2026-12-25 12:51:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 26,190 events, 1,650 book snapshots, 31 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,983 | 0 | 12:51:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 89 | 0 | 12:51:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,275 | 0 | 12:51:45 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 373 | 0 | 12:51:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 498 | 0 | 12:51:28 |
| Anthropic announces its own chip before 2028? | $100 | 8,990 | 0 | 12:51:40 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,027 | 0 | 12:51:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,242 | 0 | 12:51:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,713 | 31 | 12:51:42 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
