# Recorder status

Shift `20261230T1907-52819802098`, updated 2026-12-31 00:52:43 UTC. Paper only, public data, no keys, no orders.

This shift so far: 60,173 events, 6,252 book snapshots, 55 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,984 | 2 | 00:52:36 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 361 | 5 | 00:50:02 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,180 | 2 | 00:52:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,445 | 0 | 00:52:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,362 | 0 | 00:52:19 |
| Anthropic announces its own chip before 2028? | $100 | 20,703 | 0 | 00:52:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,596 | 0 | 00:52:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,702 | 0 | 00:52:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,840 | 46 | 00:52:37 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
