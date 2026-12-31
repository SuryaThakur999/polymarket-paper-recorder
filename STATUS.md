# Recorder status

Shift `20261231T1754-53012253907`, updated 2026-12-31 19:41:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 29,080 events, 1,910 book snapshots, 13 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 635 | 0 | 19:40:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 15,621 | 0 | 19:40:32 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,460 | 0 | 19:40:47 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 614 | 0 | 19:40:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 549 | 0 | 19:40:45 |
| Anthropic announces its own chip before 2028? | $100 | 3,288 | 0 | 19:40:54 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,510 | 13 | 19:40:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 644 | 0 | 19:41:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,759 | 0 | 19:40:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
