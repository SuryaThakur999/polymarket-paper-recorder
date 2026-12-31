# Recorder status

Shift `20261231T1226-52964305908`, updated 2026-12-31 17:12:31 UTC. Paper only, public data, no keys, no orders.

This shift so far: 74,912 events, 5,176 book snapshots, 95 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,984 | 0 | 17:11:44 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 19,845 | 3 | 17:12:31 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,373 | 5 | 17:12:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,513 | 0 | 17:12:24 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,490 | 0 | 17:12:16 |
| Anthropic announces its own chip before 2028? | $100 | 15,880 | 0 | 17:12:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 13,877 | 81 | 17:12:22 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,488 | 0 | 17:12:19 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,462 | 6 | 17:12:19 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
