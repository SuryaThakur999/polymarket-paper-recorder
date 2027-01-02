# Recorder status

Shift `20270102T0333-53242660483`, updated 2027-01-02 08:35:18 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,757 events, 5,422 book snapshots, 53 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,081 | 0 | 08:35:15 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,055 | 0 | 08:34:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,329 | 0 | 08:35:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,033 | 0 | 08:35:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,094 | 0 | 08:34:55 |
| Anthropic announces its own chip before 2028? | $100 | 5,017 | 0 | 08:35:18 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,499 | 19 | 08:35:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,149 | 0 | 08:35:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,502 | 34 | 08:35:17 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
