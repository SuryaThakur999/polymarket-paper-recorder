# Recorder status

Shift `20261211T1857-48853001028`, updated 2026-12-12 00:43:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 49,119 events, 6,204 book snapshots, 12 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,034 | 4 | 00:42:10 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,592 | 6 | 00:39:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,309 | 0 | 00:42:54 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,873 | 0 | 00:40:34 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,783 | 0 | 00:42:46 |
| Anthropic announces its own chip before 2028? | $100 | 8,116 | 0 | 00:42:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,630 | 0 | 00:42:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,828 | 2 | 00:42:40 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,954 | 0 | 00:42:41 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
