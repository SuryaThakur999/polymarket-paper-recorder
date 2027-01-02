# Recorder status

Shift `20270102T0333-53242660483`, updated 2027-01-02 04:19:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 4,448 events, 842 book snapshots, 24 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 93 | 0 | 04:12:21 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 42 | 0 | 04:08:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 324 | 0 | 04:19:36 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 430 | 0 | 04:19:24 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 165 | 0 | 04:18:39 |
| Anthropic announces its own chip before 2028? | $100 | 757 | 0 | 04:19:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 987 | 0 | 04:19:37 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 292 | 0 | 04:19:09 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,358 | 24 | 04:19:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
