# Recorder status

Shift `20270102T1222-53296697424`, updated 2027-01-02 13:38:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 16,922 events, 1,380 book snapshots, 17 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 377 | 0 | 13:38:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 567 | 0 | 13:36:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 114 | 0 | 13:34:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 745 | 0 | 13:37:17 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 770 | 0 | 13:38:05 |
| Anthropic announces its own chip before 2028? | $100 | 1,158 | 0 | 13:37:49 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,800 | 2 | 13:38:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 739 | 0 | 13:38:04 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,652 | 15 | 13:38:07 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
