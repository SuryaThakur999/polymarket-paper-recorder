# Recorder status

Shift `20261222T1229-51057542164`, updated 2026-12-22 16:30:29 UTC. Paper only, public data, no keys, no orders.

This shift so far: 78,156 events, 4,356 book snapshots, 41 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,907 | 0 | 16:30:23 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 13,800 | 0 | 16:30:18 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,597 | 0 | 16:30:29 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,241 | 32 | 16:30:02 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,362 | 0 | 16:30:17 |
| Anthropic announces its own chip before 2028? | $100 | 10,242 | 2 | 16:30:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 16,244 | 0 | 16:30:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,661 | 0 | 16:30:29 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,102 | 7 | 16:29:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
