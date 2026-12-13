# Recorder status

Shift `20261213T1108-49102060863`, updated 2026-12-13 15:24:30 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,509 events, 4,638 book snapshots, 48 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,349 | 0 | 15:24:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,790 | 0 | 15:22:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,389 | 34 | 15:24:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 210 | 0 | 15:24:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,672 | 2 | 15:24:24 |
| Anthropic announces its own chip before 2028? | $100 | 2,693 | 6 | 15:24:16 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,407 | 0 | 15:24:10 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,865 | 0 | 15:24:09 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,134 | 6 | 15:24:19 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
