# Recorder status

Shift `20261221T0454-50731258565`, updated 2026-12-21 10:10:42 UTC. Paper only, public data, no keys, no orders.

This shift so far: 92,941 events, 5,708 book snapshots, 71 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 16,127 | 2 | 10:10:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 20,876 | 0 | 10:10:34 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,988 | 0 | 10:10:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,399 | 0 | 10:10:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,938 | 0 | 10:09:23 |
| Anthropic announces its own chip before 2028? | $100 | 6,920 | 67 | 10:09:49 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 18,298 | 0 | 10:10:27 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,105 | 0 | 10:10:16 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,290 | 2 | 10:10:40 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
