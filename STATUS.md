# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-02 01:29:40 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,422 events, 4,064 book snapshots, 46 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,427 | 0 | 01:23:24 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,619 | 0 | 01:27:14 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,981 | 2 | 01:29:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,835 | 0 | 01:29:37 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,780 | 0 | 01:29:33 |
| Anthropic announces its own chip before 2028? | $100 | 7,715 | 0 | 01:29:40 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,069 | 41 | 01:29:31 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,670 | 0 | 01:28:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,326 | 3 | 01:29:39 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
