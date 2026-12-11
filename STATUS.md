# Recorder status

Shift `20261211T1857-48853001028`, updated 2026-12-11 22:43:29 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,007 events, 4,078 book snapshots, 10 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,449 | 4 | 22:43:24 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,983 | 4 | 22:42:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,847 | 0 | 22:43:29 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,907 | 0 | 22:36:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,257 | 0 | 22:43:26 |
| Anthropic announces its own chip before 2028? | $100 | 5,062 | 0 | 22:43:25 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,289 | 0 | 22:42:43 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,816 | 2 | 22:42:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,399 | 0 | 22:43:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
