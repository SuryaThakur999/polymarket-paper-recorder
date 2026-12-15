# Recorder status

Shift `20261215T1420-49561559937`, updated 2026-12-15 17:06:28 UTC. Paper only, public data, no keys, no orders.

This shift so far: 20,555 events, 3,034 book snapshots, 48 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,128 | 0 | 17:06:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,218 | 0 | 17:06:28 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,557 | 0 | 17:06:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 561 | 0 | 17:05:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,052 | 0 | 17:05:57 |
| Anthropic announces its own chip before 2028? | $100 | 2,464 | 2 | 17:04:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,064 | 32 | 17:06:23 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,162 | 0 | 17:06:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,349 | 14 | 17:06:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
