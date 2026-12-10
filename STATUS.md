# Recorder status

Shift `20261210T1302-48551748298`, updated 2026-12-10 18:03:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 37,534 events, 5,476 book snapshots, 58 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 847 | 0 | 18:03:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 778 | 16 | 18:00:51 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,195 | 6 | 18:02:45 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 9,152 | 0 | 18:02:43 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,344 | 0 | 18:03:13 |
| Anthropic announces its own chip before 2028? | $100 | 3,045 | 0 | 18:02:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,145 | 24 | 18:02:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,504 | 12 | 18:01:24 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,524 | 0 | 18:03:03 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
