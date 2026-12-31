# Recorder status

Shift `20261231T0319-52892965437`, updated 2026-12-31 08:36:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 60,169 events, 5,696 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,474 | 1 | 08:36:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,515 | 0 | 08:08:44 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,814 | 0 | 08:36:21 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,425 | 0 | 08:36:16 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,904 | 0 | 08:36:21 |
| Anthropic announces its own chip before 2028? | $100 | 15,731 | 0 | 08:36:13 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,645 | 0 | 08:36:08 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,467 | 0 | 08:36:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,194 | 39 | 08:36:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
