# Recorder status

Shift `20261223T0205-51224540124`, updated 2026-12-23 05:06:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,531 events, 3,260 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,263 | 0 | 05:03:53 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 8,841 | 5 | 05:06:11 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,865 | 0 | 05:05:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,402 | 0 | 05:06:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,579 | 0 | 05:06:13 |
| Anthropic announces its own chip before 2028? | $100 | 8,842 | 2 | 05:06:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,400 | 0 | 05:06:10 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,084 | 0 | 05:01:28 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,255 | 0 | 05:06:10 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
