# Recorder status

Shift `20270102T0333-53242665837`, updated 2027-01-02 05:19:54 UTC. Paper only, public data, no keys, no orders.

This shift so far: 10,160 events, 1,908 book snapshots, 28 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 315 | 0 | 05:18:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 191 | 0 | 05:16:58 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 798 | 0 | 05:18:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,175 | 0 | 05:19:45 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 394 | 0 | 05:19:31 |
| Anthropic announces its own chip before 2028? | $100 | 1,657 | 0 | 05:19:45 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,896 | 0 | 05:19:54 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 900 | 0 | 05:19:42 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,834 | 28 | 05:19:53 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
