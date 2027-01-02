# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 09:37:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 28,507 events, 3,516 book snapshots, 27 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 810 | 0 | 09:37:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 935 | 0 | 09:37:26 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,996 | 0 | 09:37:45 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 882 | 0 | 09:37:51 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 780 | 0 | 09:37:15 |
| Anthropic announces its own chip before 2028? | $100 | 3,351 | 0 | 09:37:44 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 14,117 | 21 | 09:37:51 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,087 | 0 | 09:37:35 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,549 | 6 | 09:37:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
