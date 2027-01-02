# Recorder status

Shift `20270102T1222-53296697424`, updated 2027-01-02 15:53:34 UTC. Paper only, public data, no keys, no orders.

This shift so far: 35,470 events, 3,800 book snapshots, 25 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 685 | 0 | 15:53:12 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,886 | 2 | 15:52:31 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 693 | 0 | 15:48:53 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,339 | 0 | 15:53:29 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,057 | 0 | 15:53:01 |
| Anthropic announces its own chip before 2028? | $100 | 3,047 | 2 | 15:53:23 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,686 | 2 | 15:53:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,486 | 0 | 15:53:32 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 12,591 | 19 | 15:53:28 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
