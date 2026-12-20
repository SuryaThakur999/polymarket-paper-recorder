# Recorder status

Shift `20261220T0410-50579304690`, updated 2026-12-20 07:56:17 UTC. Paper only, public data, no keys, no orders.

This shift so far: 60,906 events, 4,060 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 9,753 | 0 | 07:56:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,345 | 0 | 07:56:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,979 | 4 | 07:56:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,892 | 0 | 07:55:37 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,898 | 0 | 07:56:01 |
| Anthropic announces its own chip before 2028? | $100 | 4,635 | 4 | 07:55:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,875 | 0 | 07:56:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,799 | 2 | 07:56:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,730 | 1 | 07:56:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
