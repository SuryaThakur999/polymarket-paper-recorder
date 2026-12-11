# Recorder status

Shift `20261210T2240-48664799988`, updated 2026-12-11 00:41:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 13,184 events, 2,258 book snapshots, 12 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 206 | 0 | 00:40:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,636 | 0 | 00:40:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,122 | 0 | 00:41:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,355 | 1 | 00:40:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,057 | 0 | 00:40:59 |
| Anthropic announces its own chip before 2028? | $100 | 1,222 | 0 | 00:41:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,810 | 5 | 00:41:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,451 | 2 | 00:40:30 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,325 | 4 | 00:40:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
