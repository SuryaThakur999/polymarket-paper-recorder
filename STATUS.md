# Recorder status

Shift `20261220T0410-50579309428`, updated 2026-12-20 09:55:49 UTC. Paper only, public data, no keys, no orders.

This shift so far: 95,080 events, 6,238 book snapshots, 11 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 13,552 | 0 | 09:55:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10,173 | 0 | 09:55:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 20,445 | 4 | 09:55:31 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 10,113 | 0 | 09:55:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,544 | 0 | 09:55:37 |
| Anthropic announces its own chip before 2028? | $100 | 7,365 | 4 | 09:55:18 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,893 | 0 | 09:55:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,725 | 2 | 09:54:56 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,270 | 1 | 09:55:31 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
