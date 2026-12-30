# Recorder status

Shift `20261230T0002-52642031424`, updated 2026-12-30 02:18:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 21,788 events, 2,474 book snapshots, 39 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,696 | 0 | 02:17:52 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 243 | 0 | 02:17:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,346 | 1 | 02:18:24 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 900 | 0 | 02:18:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 202 | 0 | 02:15:28 |
| Anthropic announces its own chip before 2028? | $100 | 7,712 | 0 | 02:18:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,873 | 2 | 02:18:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 687 | 0 | 02:18:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,129 | 36 | 02:18:33 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
