# Recorder status

Shift `20261223T0603-51261877972`, updated 2026-12-23 08:03:58 UTC. Paper only, public data, no keys, no orders.

This shift so far: 25,614 events, 2,250 book snapshots, 2 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,155 | 0 | 08:02:54 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,145 | 0 | 08:03:57 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,932 | 0 | 08:03:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,642 | 2 | 08:03:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,451 | 0 | 08:03:54 |
| Anthropic announces its own chip before 2028? | $100 | 3,360 | 0 | 08:03:51 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,565 | 0 | 08:03:46 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,063 | 0 | 08:03:16 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,301 | 0 | 08:03:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
