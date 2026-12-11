# Recorder status

Shift `20261211T0331-48706429882`, updated 2026-12-11 09:02:48 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,664 events, 5,942 book snapshots, 22 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,726 | 1 | 09:02:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,360 | 0 | 09:02:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,217 | 0 | 09:01:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,023 | 4 | 09:01:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,506 | 0 | 09:02:19 |
| Anthropic announces its own chip before 2028? | $100 | 9,319 | 0 | 09:02:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,988 | 0 | 09:02:36 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,266 | 15 | 09:02:46 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,259 | 2 | 09:02:17 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
