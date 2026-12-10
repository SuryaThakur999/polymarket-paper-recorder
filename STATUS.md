# Recorder status

Shift `20261210T1302-48551748298`, updated 2026-12-10 16:48:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 32,277 events, 4,120 book snapshots, 46 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 616 | 0 | 16:47:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 643 | 7 | 16:47:38 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,906 | 6 | 16:46:51 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,844 | 0 | 16:45:48 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,084 | 0 | 16:47:59 |
| Anthropic announces its own chip before 2028? | $100 | 2,166 | 0 | 16:47:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,149 | 21 | 16:47:52 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,792 | 12 | 16:48:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,077 | 0 | 16:47:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
