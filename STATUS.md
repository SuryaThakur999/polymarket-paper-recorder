# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 09:07:48 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,567 events, 2,992 book snapshots, 25 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 721 | 0 | 09:07:39 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 755 | 0 | 09:06:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,413 | 0 | 09:07:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 518 | 0 | 09:07:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 634 | 0 | 09:07:33 |
| Anthropic announces its own chip before 2028? | $100 | 2,866 | 0 | 09:07:41 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,275 | 19 | 09:07:40 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,805 | 0 | 09:07:46 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,580 | 6 | 09:07:47 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
