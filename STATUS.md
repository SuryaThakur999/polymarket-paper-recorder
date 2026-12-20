# Recorder status

Shift `20261220T0410-50579309428`, updated 2026-12-20 05:40:54 UTC. Paper only, public data, no keys, no orders.

This shift so far: 24,063 events, 1,642 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,757 | 0 | 05:40:52 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,181 | 0 | 05:40:54 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,294 | 4 | 05:40:46 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,160 | 0 | 05:40:43 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,323 | 0 | 05:40:49 |
| Anthropic announces its own chip before 2028? | $100 | 1,964 | 0 | 05:40:54 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,797 | 0 | 05:40:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,411 | 0 | 05:40:52 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,176 | 1 | 05:40:36 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
