# Recorder status

Shift `20261213T2126-49166029133`, updated 2026-12-14 00:42:16 UTC. Paper only, public data, no keys, no orders.

This shift so far: 21,342 events, 3,524 book snapshots, 21 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,048 | 0 | 00:42:13 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,609 | 10 | 00:41:32 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,999 | 0 | 00:41:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 125 | 0 | 00:12:47 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,184 | 0 | 00:42:16 |
| Anthropic announces its own chip before 2028? | $100 | 2,177 | 4 | 00:42:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,825 | 0 | 00:41:49 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,487 | 0 | 00:40:43 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,888 | 7 | 00:41:27 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
