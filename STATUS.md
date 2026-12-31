# Recorder status

Shift `20261230T2125-52843134715`, updated 2026-12-31 02:42:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 53,109 events, 5,724 book snapshots, 42 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,712 | 4 | 02:42:04 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,242 | 5 | 02:42:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,472 | 2 | 02:42:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,517 | 0 | 02:42:30 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,289 | 0 | 02:42:52 |
| Anthropic announces its own chip before 2028? | $100 | 20,748 | 2 | 02:42:54 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,174 | 0 | 02:42:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,638 | 0 | 02:42:46 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,317 | 29 | 02:42:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
