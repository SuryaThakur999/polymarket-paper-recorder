# Recorder status

Shift `20261220T0503-50583890356`, updated 2026-12-20 06:19:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 21,200 events, 1,372 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,262 | 0 | 06:18:59 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,323 | 0 | 06:19:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,868 | 2 | 06:18:59 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,816 | 0 | 06:18:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,109 | 0 | 06:19:00 |
| Anthropic announces its own chip before 2028? | $100 | 1,637 | 2 | 06:18:51 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,648 | 0 | 06:18:57 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,695 | 0 | 06:18:47 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 842 | 0 | 06:18:53 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
