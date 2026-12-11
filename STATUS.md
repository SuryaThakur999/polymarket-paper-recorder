# Recorder status

Shift `20261211T0317-48704584278`, updated 2026-12-11 09:02:21 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,448 events, 6,302 book snapshots, 22 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,872 | 1 | 09:02:05 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,456 | 0 | 09:00:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,646 | 0 | 09:01:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,019 | 4 | 09:01:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,923 | 0 | 09:02:12 |
| Anthropic announces its own chip before 2028? | $100 | 9,517 | 0 | 09:02:15 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,094 | 0 | 09:02:11 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,549 | 15 | 09:01:36 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,372 | 2 | 09:01:41 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
