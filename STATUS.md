# Recorder status

Shift `20261211T1857-48853011970`, updated 2026-12-11 21:58:26 UTC. Paper only, public data, no keys, no orders.

This shift so far: 22,228 events, 3,250 book snapshots, 10 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,289 | 4 | 21:57:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,915 | 4 | 21:55:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,582 | 0 | 21:58:21 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,323 | 0 | 21:56:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,986 | 0 | 21:56:50 |
| Anthropic announces its own chip before 2028? | $100 | 3,052 | 0 | 21:58:25 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,472 | 0 | 21:58:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,137 | 2 | 21:58:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,472 | 0 | 21:58:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
