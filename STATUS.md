# Recorder status

Shift `20270102T1222-53296692023`, updated 2027-01-02 16:53:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 43,953 events, 4,970 book snapshots, 25 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 906 | 0 | 16:53:05 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,224 | 2 | 16:51:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,097 | 0 | 16:52:45 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,333 | 0 | 16:53:26 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,555 | 0 | 16:51:58 |
| Anthropic announces its own chip before 2028? | $100 | 4,254 | 2 | 16:53:22 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,608 | 2 | 16:53:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,198 | 0 | 16:53:33 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 13,778 | 19 | 16:53:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
