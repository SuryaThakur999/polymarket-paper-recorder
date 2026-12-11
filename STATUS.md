# Recorder status

Shift `20261210T2240-48664785924`, updated 2026-12-11 00:41:06 UTC. Paper only, public data, no keys, no orders.

This shift so far: 13,175 events, 2,222 book snapshots, 12 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 206 | 0 | 00:41:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,639 | 0 | 00:40:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,119 | 0 | 00:41:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,354 | 1 | 00:40:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,053 | 0 | 00:40:59 |
| Anthropic announces its own chip before 2028? | $100 | 1,220 | 0 | 00:41:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,808 | 5 | 00:41:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,450 | 2 | 00:40:30 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,326 | 4 | 00:40:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
