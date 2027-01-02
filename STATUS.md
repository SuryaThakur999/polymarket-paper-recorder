# Recorder status

Shift `20270102T0333-53242660483`, updated 2027-01-02 08:05:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 32,396 events, 4,876 book snapshots, 47 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 869 | 0 | 07:48:34 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 884 | 0 | 08:04:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,136 | 0 | 08:05:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,950 | 0 | 08:04:44 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 944 | 0 | 08:05:06 |
| Anthropic announces its own chip before 2028? | $100 | 4,419 | 0 | 08:05:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 13,425 | 19 | 08:05:11 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,865 | 0 | 08:05:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,904 | 28 | 08:05:11 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
