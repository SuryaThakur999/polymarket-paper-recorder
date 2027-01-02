# Recorder status

Shift `20270102T0333-53242660483`, updated 2027-01-02 03:49:32 UTC. Paper only, public data, no keys, no orders.

This shift so far: 1,493 events, 288 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 65 | 0 | 03:46:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10 | 0 | 03:49:22 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 80 | 0 | 03:49:19 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 133 | 0 | 03:48:56 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 56 | 0 | 03:49:05 |
| Anthropic announces its own chip before 2028? | $100 | 251 | 0 | 03:49:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 176 | 0 | 03:49:30 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 119 | 0 | 03:49:21 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 603 | 7 | 03:49:31 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
