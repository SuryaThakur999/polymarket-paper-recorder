# Recorder status

Shift `20261211T1857-48853001028`, updated 2026-12-11 21:43:19 UTC. Paper only, public data, no keys, no orders.

This shift so far: 19,654 events, 2,998 book snapshots, 10 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,218 | 4 | 21:43:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,890 | 4 | 21:43:08 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,152 | 0 | 21:43:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,992 | 0 | 21:36:33 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,598 | 0 | 21:43:19 |
| Anthropic announces its own chip before 2028? | $100 | 2,415 | 0 | 21:43:15 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,180 | 0 | 21:43:17 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,898 | 2 | 21:43:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,311 | 0 | 21:43:07 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
