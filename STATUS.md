# Recorder status

Shift `20261224T0023-51472491972`, updated 2026-12-24 05:40:33 UTC. Paper only, public data, no keys, no orders.

This shift so far: 85,555 events, 5,676 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 9,399 | 0 | 05:40:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 18,511 | 1 | 05:39:44 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 15,750 | 0 | 05:40:32 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,803 | 2 | 05:40:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,864 | 0 | 05:40:20 |
| Anthropic announces its own chip before 2028? | $100 | 14,109 | 2 | 05:40:29 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 14,575 | 3 | 05:40:26 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 784 | 0 | 05:38:44 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,760 | 0 | 05:40:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
