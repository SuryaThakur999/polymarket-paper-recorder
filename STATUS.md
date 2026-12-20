# Recorder status

Shift `20261219T1907-50527708360`, updated 2026-12-20 00:08:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 64,519 events, 5,440 book snapshots, 26 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 14,847 | 0 | 00:08:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,807 | 0 | 00:08:22 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,671 | 0 | 00:08:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,572 | 0 | 00:08:42 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,588 | 0 | 00:07:27 |
| Anthropic announces its own chip before 2028? | $100 | 5,684 | 0 | 00:08:41 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,445 | 0 | 00:08:41 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,958 | 0 | 00:08:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,947 | 26 | 00:08:40 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
