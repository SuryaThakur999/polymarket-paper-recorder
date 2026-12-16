# Recorder status

Shift `20261216T0045-49686400153`, updated 2026-12-16 02:01:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 11,110 events, 1,398 book snapshots, 44 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,411 | 0 | 02:00:58 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,017 | 0 | 02:00:50 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,090 | 0 | 02:01:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 777 | 0 | 02:00:22 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,380 | 0 | 02:00:49 |
| Anthropic announces its own chip before 2028? | $100 | 1,014 | 4 | 02:00:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 619 | 40 | 02:00:55 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 332 | 0 | 02:00:39 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 470 | 0 | 02:00:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
