# Recorder status

Shift `20261231T0625-52915599238`, updated 2026-12-31 11:27:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 66,992 events, 5,448 book snapshots, 23 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,653 | 0 | 11:27:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,702 | 0 | 11:23:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 26,253 | 16 | 11:26:59 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,185 | 0 | 11:26:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,529 | 0 | 11:26:54 |
| Anthropic announces its own chip before 2028? | $100 | 13,370 | 0 | 11:27:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,257 | 0 | 11:26:54 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,276 | 0 | 11:27:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,770 | 7 | 11:26:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
