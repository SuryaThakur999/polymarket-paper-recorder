# Recorder status

Shift `20270102T0333-53242660483`, updated 2027-01-02 06:04:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 15,052 events, 2,718 book snapshots, 28 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 493 | 0 | 06:04:38 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 296 | 0 | 06:04:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,126 | 0 | 06:04:24 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,632 | 0 | 06:04:26 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 535 | 0 | 06:04:13 |
| Anthropic announces its own chip before 2028? | $100 | 2,409 | 0 | 06:04:49 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,779 | 0 | 06:04:50 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,437 | 0 | 06:04:46 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,345 | 28 | 06:04:31 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
