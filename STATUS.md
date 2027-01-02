# Recorder status

Shift `20270102T1222-53296692023`, updated 2027-01-02 15:23:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,868 events, 3,368 book snapshots, 25 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 662 | 0 | 15:21:27 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,409 | 2 | 15:22:58 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 648 | 0 | 15:22:42 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,935 | 0 | 15:23:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,830 | 0 | 15:23:24 |
| Anthropic announces its own chip before 2028? | $100 | 2,717 | 2 | 15:23:23 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,686 | 2 | 15:23:19 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,827 | 0 | 15:23:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 12,154 | 19 | 15:23:20 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
