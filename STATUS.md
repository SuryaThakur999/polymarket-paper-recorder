# Recorder status

Shift `20261208T2145-48168778642`, updated 2026-12-09 02:01:20 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,271 events, 4,618 book snapshots, 43 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 651 | 0 | 02:00:36 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 902 | 0 | 02:01:12 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,475 | 10 | 02:00:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,764 | 18 | 01:59:34 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,337 | 5 | 02:01:00 |
| Anthropic announces its own chip before 2028? | $100 | 3,528 | 0 | 02:00:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,873 | 0 | 02:00:46 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,807 | 8 | 02:01:19 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,934 | 2 | 02:01:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
