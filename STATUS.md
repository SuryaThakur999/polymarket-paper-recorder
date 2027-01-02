# Recorder status

Shift `20270102T0333-53242660483`, updated 2027-01-02 05:04:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 8,749 events, 1,656 book snapshots, 28 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 284 | 0 | 05:01:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 162 | 0 | 05:04:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 672 | 0 | 05:04:40 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 978 | 0 | 05:04:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 356 | 0 | 05:04:43 |
| Anthropic announces its own chip before 2028? | $100 | 1,452 | 0 | 05:04:26 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,642 | 0 | 05:04:41 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 818 | 0 | 05:04:34 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,385 | 28 | 05:04:40 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
