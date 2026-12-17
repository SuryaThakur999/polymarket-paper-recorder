# Recorder status

Shift `20261217T0059-49946377667`, updated 2026-12-17 05:00:13 UTC. Paper only, public data, no keys, no orders.

This shift so far: 41,944 events, 4,356 book snapshots, 46 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,881 | 0 | 05:00:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,387 | 0 | 05:00:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,347 | 13 | 05:00:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,168 | 0 | 04:59:54 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,648 | 0 | 05:00:03 |
| Anthropic announces its own chip before 2028? | $100 | 3,883 | 0 | 04:59:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,322 | 33 | 05:00:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,601 | 0 | 04:59:55 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,707 | 0 | 05:00:11 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
