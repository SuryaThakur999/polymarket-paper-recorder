# Recorder status

Shift `20270102T1222-53296697424`, updated 2027-01-02 16:08:39 UTC. Paper only, public data, no keys, no orders.

This shift so far: 37,222 events, 4,070 book snapshots, 25 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 714 | 0 | 16:02:52 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,967 | 2 | 16:08:18 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 723 | 0 | 16:08:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,541 | 0 | 16:08:33 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,216 | 0 | 16:08:18 |
| Anthropic announces its own chip before 2028? | $100 | 3,376 | 2 | 16:08:39 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,119 | 2 | 16:08:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,753 | 0 | 16:08:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 12,813 | 19 | 16:08:27 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
