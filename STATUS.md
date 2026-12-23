# Recorder status

Shift `20261223T0603-51261877972`, updated 2026-12-23 08:49:06 UTC. Paper only, public data, no keys, no orders.

This shift so far: 35,494 events, 3,060 book snapshots, 2 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,041 | 0 | 08:48:38 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10,097 | 0 | 08:48:54 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,861 | 0 | 08:48:59 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,292 | 2 | 08:48:37 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,020 | 0 | 08:49:06 |
| Anthropic announces its own chip before 2028? | $100 | 4,240 | 0 | 08:49:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,221 | 0 | 08:49:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,278 | 0 | 08:48:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,444 | 0 | 08:49:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
