# Recorder status

Shift `20270102T0333-53242665837`, updated 2027-01-02 07:50:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,640 events, 4,606 book snapshots, 47 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 869 | 0 | 07:48:34 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 779 | 0 | 07:45:27 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,040 | 0 | 07:50:22 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,911 | 0 | 07:50:17 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 914 | 0 | 07:49:18 |
| Anthropic announces its own chip before 2028? | $100 | 4,205 | 0 | 07:49:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,565 | 19 | 07:50:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,778 | 0 | 07:50:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,580 | 28 | 07:50:13 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
