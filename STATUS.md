# Recorder status

Shift `20261210T2240-48664799988`, updated 2026-12-11 02:26:19 UTC. Paper only, public data, no keys, no orders.

This shift so far: 24,101 events, 4,130 book snapshots, 12 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 433 | 0 | 02:24:56 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,874 | 0 | 02:18:40 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,135 | 0 | 02:26:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,459 | 1 | 02:25:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,888 | 0 | 02:26:17 |
| Anthropic announces its own chip before 2028? | $100 | 2,136 | 0 | 02:26:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,898 | 5 | 02:25:44 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,070 | 2 | 02:24:32 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,208 | 4 | 02:25:48 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
