# Recorder status

Shift `20261220T2335-50695530485`, updated 2026-12-21 00:36:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 13,976 events, 1,098 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,431 | 0 | 00:36:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,049 | 0 | 00:35:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,377 | 1 | 00:36:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 420 | 0 | 00:35:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 619 | 1 | 00:35:56 |
| Anthropic announces its own chip before 2028? | $100 | 1,288 | 6 | 00:36:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,036 | 0 | 00:36:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,386 | 0 | 00:35:46 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,370 | 0 | 00:35:53 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
