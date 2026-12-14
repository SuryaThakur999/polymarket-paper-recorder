# Recorder status

Shift `20261214T1730-49348375978`, updated 2026-12-14 21:00:47 UTC. Paper only, public data, no keys, no orders.

This shift so far: 22,516 events, 3,824 book snapshots, 60 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,248 | 0 | 21:00:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,067 | 2 | 21:00:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,359 | 0 | 21:00:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 807 | 0 | 21:00:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,565 | 0 | 20:59:58 |
| Anthropic announces its own chip before 2028? | $100 | 2,885 | 0 | 21:00:30 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,955 | 53 | 21:00:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,963 | 2 | 21:00:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,667 | 3 | 21:00:42 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
