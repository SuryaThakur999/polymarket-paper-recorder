# Recorder status

Shift `20261220T1017-50612393494`, updated 2026-12-20 15:34:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 96,816 events, 5,734 book snapshots, 13 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 18,098 | 5 | 15:34:15 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,026 | 0 | 15:34:14 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,813 | 0 | 15:34:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 10,347 | 2 | 15:34:05 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,683 | 2 | 15:32:20 |
| Anthropic announces its own chip before 2028? | $100 | 8,827 | 0 | 15:34:22 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,121 | 0 | 15:34:11 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,964 | 0 | 15:18:35 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,938 | 4 | 15:34:20 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
