# Recorder status

Shift `20270102T0333-53242660483`, updated 2027-01-02 05:49:51 UTC. Paper only, public data, no keys, no orders.

This shift so far: 13,530 events, 2,448 book snapshots, 28 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 489 | 0 | 05:43:55 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 246 | 0 | 05:43:04 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,025 | 0 | 05:49:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,578 | 0 | 05:49:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 498 | 0 | 05:49:27 |
| Anthropic announces its own chip before 2028? | $100 | 2,127 | 0 | 05:49:28 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,152 | 0 | 05:49:40 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,277 | 0 | 05:49:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,138 | 28 | 05:49:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
