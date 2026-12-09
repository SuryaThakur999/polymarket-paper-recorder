# Recorder status

Shift `20261208T2145-48168778642`, updated 2026-12-09 01:01:11 UTC. Paper only, public data, no keys, no orders.

This shift so far: 17,449 events, 3,554 book snapshots, 41 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 408 | 0 | 01:01:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 718 | 0 | 01:01:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,201 | 10 | 01:01:08 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,615 | 18 | 01:01:04 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,870 | 5 | 01:00:35 |
| Anthropic announces its own chip before 2028? | $100 | 2,801 | 0 | 01:00:13 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,180 | 0 | 01:01:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,173 | 6 | 01:00:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,484 | 2 | 01:01:11 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
