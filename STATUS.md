# Recorder status

Shift `20261230T1906-52819810650`, updated 2026-12-31 00:52:32 UTC. Paper only, public data, no keys, no orders.

This shift so far: 60,166 events, 6,216 book snapshots, 55 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,985 | 2 | 00:52:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 361 | 5 | 00:50:02 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,185 | 2 | 00:52:22 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,438 | 0 | 00:52:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,362 | 0 | 00:52:19 |
| Anthropic announces its own chip before 2028? | $100 | 20,706 | 0 | 00:52:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,592 | 0 | 00:52:27 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,701 | 0 | 00:52:24 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,836 | 46 | 00:52:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
