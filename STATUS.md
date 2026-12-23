# Recorder status

Shift `20261223T0603-51261877972`, updated 2026-12-23 08:34:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 32,023 events, 2,790 book snapshots, 2 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,621 | 0 | 08:33:53 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,169 | 0 | 08:33:53 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,100 | 0 | 08:34:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,110 | 2 | 08:33:56 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,787 | 0 | 08:33:59 |
| Anthropic announces its own chip before 2028? | $100 | 4,016 | 0 | 08:34:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,078 | 0 | 08:33:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,183 | 0 | 08:33:42 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,959 | 0 | 08:34:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
