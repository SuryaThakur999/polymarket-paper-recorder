# Recorder status

Shift `20261216T0045-49686400153`, updated 2026-12-16 05:01:32 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,840 events, 4,636 book snapshots, 63 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 9,461 | 0 | 05:01:30 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,144 | 0 | 05:01:27 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,897 | 0 | 05:00:49 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,355 | 0 | 05:01:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,493 | 2 | 05:01:29 |
| Anthropic announces its own chip before 2028? | $100 | 3,229 | 6 | 05:00:59 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,517 | 55 | 05:01:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,481 | 0 | 05:00:35 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,263 | 0 | 05:01:29 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
