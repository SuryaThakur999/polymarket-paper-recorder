# Recorder status

Shift `20261231T0625-52915599238`, updated 2026-12-31 11:12:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 62,900 events, 5,196 book snapshots, 23 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,516 | 0 | 11:12:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,690 | 0 | 11:11:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 23,483 | 16 | 11:12:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,990 | 0 | 11:11:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,409 | 0 | 11:11:39 |
| Anthropic announces its own chip before 2028? | $100 | 12,823 | 0 | 11:12:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,139 | 0 | 11:11:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,222 | 0 | 11:11:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,630 | 7 | 11:12:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
