# Recorder status

Shift `20261217T0059-49946377667`, updated 2026-12-17 05:45:20 UTC. Paper only, public data, no keys, no orders.

This shift so far: 49,490 events, 5,152 book snapshots, 50 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,649 | 0 | 05:45:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,082 | 0 | 05:45:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,809 | 15 | 05:44:32 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,488 | 0 | 05:45:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,292 | 0 | 05:44:43 |
| Anthropic announces its own chip before 2028? | $100 | 4,635 | 0 | 05:45:06 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,227 | 33 | 05:45:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,788 | 0 | 05:44:39 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,520 | 2 | 05:45:13 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
