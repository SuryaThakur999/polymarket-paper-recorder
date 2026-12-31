# Recorder status

Shift `20261231T0625-52915599238`, updated 2026-12-31 11:42:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 68,829 events, 5,718 book snapshots, 23 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,776 | 0 | 11:42:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,716 | 0 | 11:37:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 26,312 | 16 | 11:41:59 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,312 | 0 | 11:41:29 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,631 | 0 | 11:41:23 |
| Anthropic announces its own chip before 2028? | $100 | 14,303 | 0 | 11:42:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,408 | 0 | 11:41:54 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,336 | 0 | 11:42:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,035 | 7 | 11:42:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
