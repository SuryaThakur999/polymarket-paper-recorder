# Recorder status

Shift `20270102T1222-53296692023`, updated 2027-01-02 13:22:58 UTC. Paper only, public data, no keys, no orders.

This shift so far: 14,358 events, 1,180 book snapshots, 15 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 301 | 0 | 13:20:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 515 | 0 | 13:22:28 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 104 | 0 | 13:20:50 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 642 | 0 | 13:22:50 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 631 | 0 | 13:22:37 |
| Anthropic announces its own chip before 2028? | $100 | 953 | 0 | 13:22:49 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,541 | 2 | 13:22:44 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 567 | 0 | 13:22:52 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,104 | 13 | 13:22:54 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
