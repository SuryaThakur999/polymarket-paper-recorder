# Recorder status

Shift `20261211T0317-48704584278`, updated 2026-12-11 08:17:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 38,484 events, 5,490 book snapshots, 20 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,750 | 1 | 08:12:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,278 | 0 | 08:17:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,553 | 0 | 08:17:42 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,913 | 4 | 08:08:26 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,855 | 0 | 08:17:47 |
| Anthropic announces its own chip before 2028? | $100 | 8,388 | 0 | 08:17:51 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,699 | 0 | 08:17:50 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,160 | 15 | 08:17:09 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,888 | 0 | 08:17:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
