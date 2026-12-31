# Recorder status

Shift `20261231T0319-52892965437`, updated 2026-12-31 08:21:20 UTC. Paper only, public data, no keys, no orders.

This shift so far: 58,008 events, 5,426 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,375 | 1 | 08:21:09 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,515 | 0 | 08:08:44 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,601 | 0 | 08:20:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,261 | 0 | 08:21:12 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,778 | 0 | 08:20:46 |
| Anthropic announces its own chip before 2028? | $100 | 15,021 | 0 | 08:21:16 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,217 | 0 | 08:21:13 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,405 | 0 | 08:21:03 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,835 | 39 | 08:21:13 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
