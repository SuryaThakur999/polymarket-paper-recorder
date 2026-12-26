# Recorder status

Shift `20261226T0000-51867741793`, updated 2026-12-26 03:01:28 UTC. Paper only, public data, no keys, no orders.

This shift so far: 38,455 events, 3,260 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,134 | 0 | 03:01:23 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 251 | 2 | 03:00:53 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,035 | 0 | 03:01:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,135 | 0 | 03:00:51 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,400 | 0 | 03:01:28 |
| Anthropic announces its own chip before 2028? | $100 | 15,252 | 0 | 03:01:22 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,100 | 0 | 03:01:18 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,853 | 0 | 03:01:27 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,295 | 4 | 03:01:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
