# Recorder status

Shift `20261220T1017-50612398032`, updated 2026-12-20 15:49:20 UTC. Paper only, public data, no keys, no orders.

This shift so far: 100,816 events, 5,968 book snapshots, 13 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 19,211 | 5 | 15:49:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,337 | 0 | 15:49:19 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 18,367 | 0 | 15:49:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 10,508 | 2 | 15:49:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,836 | 2 | 15:49:19 |
| Anthropic announces its own chip before 2028? | $100 | 9,363 | 0 | 15:49:20 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,598 | 0 | 15:49:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,021 | 0 | 15:48:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,578 | 4 | 15:49:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
