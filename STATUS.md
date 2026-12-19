# Recorder status

Shift `20261219T1907-50527708360`, updated 2026-12-19 22:23:27 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,125 events, 3,550 book snapshots, 26 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 9,733 | 0 | 22:23:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,208 | 0 | 22:23:18 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,038 | 0 | 22:23:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,843 | 0 | 22:23:05 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,788 | 0 | 22:23:26 |
| Anthropic announces its own chip before 2028? | $100 | 3,811 | 0 | 22:23:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,943 | 0 | 22:23:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,566 | 0 | 22:23:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,195 | 26 | 22:23:21 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
