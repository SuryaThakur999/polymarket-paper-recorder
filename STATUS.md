# Recorder status

Shift `20261211T0331-48706429882`, updated 2026-12-11 08:32:41 UTC. Paper only, public data, no keys, no orders.

This shift so far: 38,180 events, 5,400 book snapshots, 20 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,637 | 1 | 08:28:51 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,201 | 0 | 08:32:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,156 | 0 | 08:32:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,922 | 4 | 08:28:43 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,780 | 0 | 08:32:39 |
| Anthropic announces its own chip before 2028? | $100 | 8,664 | 0 | 08:32:39 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,748 | 0 | 08:32:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,089 | 15 | 08:32:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,983 | 0 | 08:32:30 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
