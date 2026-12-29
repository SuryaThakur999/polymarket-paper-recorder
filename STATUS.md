# Recorder status

Shift `20261229T0710-52470469054`, updated 2026-12-29 11:42:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 66,648 events, 4,954 book snapshots, 65 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,333 | 0 | 11:41:11 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,045 | 0 | 11:42:04 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,818 | 27 | 11:41:45 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,031 | 0 | 11:41:27 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,099 | 0 | 11:41:47 |
| Anthropic announces its own chip before 2028? | $100 | 20,458 | 3 | 11:42:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 17,433 | 0 | 11:42:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 850 | 0 | 11:36:32 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 14,581 | 35 | 11:42:04 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
