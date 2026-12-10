# Recorder status

Shift `20261210T1302-48551748298`, updated 2026-12-10 17:33:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 35,530 events, 4,932 book snapshots, 55 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 728 | 0 | 17:29:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 764 | 16 | 17:32:21 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,045 | 6 | 17:32:15 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 9,107 | 0 | 17:30:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,800 | 0 | 17:32:26 |
| Anthropic announces its own chip before 2028? | $100 | 2,732 | 0 | 17:33:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,629 | 21 | 17:33:10 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,355 | 12 | 17:32:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,370 | 0 | 17:32:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
