# Recorder status

Shift `20261215T1420-49561572305`, updated 2026-12-15 17:06:26 UTC. Paper only, public data, no keys, no orders.

This shift so far: 20,615 events, 3,000 book snapshots, 49 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,126 | 0 | 17:06:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,236 | 0 | 17:06:21 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,601 | 0 | 17:06:25 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 559 | 0 | 17:05:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,050 | 0 | 17:05:57 |
| Anthropic announces its own chip before 2028? | $100 | 2,463 | 2 | 17:04:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,064 | 32 | 17:06:23 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,160 | 0 | 17:06:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,356 | 15 | 17:06:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
