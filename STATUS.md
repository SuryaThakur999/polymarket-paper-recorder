# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 11:38:11 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,167 events, 5,662 book snapshots, 31 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,343 | 0 | 11:36:39 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,376 | 0 | 11:36:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,165 | 2 | 11:37:30 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,965 | 0 | 11:38:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,760 | 0 | 11:37:55 |
| Anthropic announces its own chip before 2028? | $100 | 5,902 | 2 | 11:38:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 16,750 | 21 | 11:38:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,543 | 0 | 11:38:06 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,363 | 6 | 11:38:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
