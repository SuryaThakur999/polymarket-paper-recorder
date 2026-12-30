# Recorder status

Shift `20261230T1907-52819802098`, updated 2026-12-30 22:23:11 UTC. Paper only, public data, no keys, no orders.

This shift so far: 34,550 events, 3,558 book snapshots, 37 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,756 | 1 | 22:23:10 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 28 | 0 | 22:00:24 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,552 | 2 | 22:23:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,760 | 0 | 22:23:04 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,734 | 0 | 22:22:52 |
| Anthropic announces its own chip before 2028? | $100 | 10,421 | 0 | 22:23:12 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,849 | 0 | 22:22:38 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 793 | 0 | 22:22:57 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,657 | 34 | 22:23:10 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
