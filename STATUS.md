# Recorder status

Shift `20270102T1222-53296692023`, updated 2027-01-02 14:08:08 UTC. Paper only, public data, no keys, no orders.

This shift so far: 21,072 events, 2,028 book snapshots, 17 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 564 | 0 | 14:07:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 728 | 0 | 14:04:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 256 | 0 | 14:07:26 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,014 | 0 | 14:08:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,104 | 0 | 14:08:07 |
| Anthropic announces its own chip before 2028? | $100 | 1,701 | 0 | 14:08:05 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,399 | 2 | 14:08:03 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,301 | 0 | 14:08:03 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,005 | 15 | 14:07:54 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
