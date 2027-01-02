# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 10:23:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 33,853 events, 4,328 book snapshots, 29 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,071 | 0 | 10:21:39 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,085 | 0 | 10:22:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,329 | 0 | 10:22:46 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,327 | 0 | 10:22:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,020 | 0 | 10:21:39 |
| Anthropic announces its own chip before 2028? | $100 | 4,335 | 2 | 10:22:50 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,259 | 21 | 10:22:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,535 | 0 | 10:23:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,892 | 6 | 10:22:59 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
