# Recorder status

Shift `20261226T1104-51938534850`, updated 2026-12-26 12:50:34 UTC. Paper only, public data, no keys, no orders.

This shift so far: 22,846 events, 1,920 book snapshots, 23 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,552 | 0 | 12:49:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 148 | 0 | 12:50:26 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,699 | 0 | 12:50:20 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 363 | 0 | 12:49:47 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,423 | 0 | 12:49:46 |
| Anthropic announces its own chip before 2028? | $100 | 5,292 | 0 | 12:49:26 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,091 | 17 | 12:50:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,450 | 0 | 12:50:28 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,829 | 6 | 12:50:34 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
