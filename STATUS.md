# Recorder status

Shift `20261231T0625-52915599238`, updated 2026-12-31 07:11:25 UTC. Paper only, public data, no keys, no orders.

This shift so far: 9,088 events, 830 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 213 | 0 | 07:10:47 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,806 | 0 | 07:09:33 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 617 | 0 | 07:11:15 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 469 | 0 | 07:11:24 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 426 | 0 | 07:11:15 |
| Anthropic announces its own chip before 2028? | $100 | 2,489 | 0 | 07:11:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,823 | 0 | 07:11:18 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 195 | 0 | 07:11:24 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,050 | 5 | 07:11:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
