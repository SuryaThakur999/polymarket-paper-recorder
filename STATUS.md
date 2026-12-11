# Recorder status

Shift `20261210T2240-48664799988`, updated 2026-12-11 00:26:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 11,939 events, 1,988 book snapshots, 12 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 185 | 0 | 00:25:38 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,602 | 0 | 00:25:54 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 973 | 0 | 00:25:44 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,304 | 1 | 00:25:58 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,694 | 0 | 00:24:30 |
| Anthropic announces its own chip before 2028? | $100 | 1,102 | 0 | 00:25:49 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,627 | 5 | 00:25:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,267 | 2 | 00:22:54 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,185 | 4 | 00:25:58 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
