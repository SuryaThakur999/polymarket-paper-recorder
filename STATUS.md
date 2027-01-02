# Recorder status

Shift `20270102T0333-53242665837`, updated 2027-01-02 07:20:16 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,917 events, 4,064 book snapshots, 45 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 678 | 0 | 07:17:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 715 | 0 | 07:20:15 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,673 | 0 | 07:19:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,828 | 0 | 07:19:37 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 817 | 0 | 07:20:15 |
| Anthropic announces its own chip before 2028? | $100 | 3,749 | 0 | 07:20:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,800 | 17 | 07:20:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,400 | 0 | 07:20:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,257 | 28 | 07:20:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
