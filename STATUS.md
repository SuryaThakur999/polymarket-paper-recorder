# Recorder status

Shift `20261229T0252-52436449725`, updated 2026-12-29 03:24:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 5,000 events, 558 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 315 | 0 | 03:24:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 119 | 0 | 03:24:18 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 852 | 0 | 03:24:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 130 | 0 | 03:24:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 151 | 0 | 03:24:26 |
| Anthropic announces its own chip before 2028? | $100 | 2,496 | 0 | 03:24:41 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 614 | 0 | 03:24:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 78 | 0 | 03:22:51 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 245 | 6 | 03:24:13 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
