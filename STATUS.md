# Recorder status

Shift `20270102T0333-53242665837`, updated 2027-01-02 06:35:08 UTC. Paper only, public data, no keys, no orders.

This shift so far: 18,367 events, 3,258 book snapshots, 28 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 591 | 0 | 06:34:57 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 459 | 0 | 06:34:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,367 | 0 | 06:34:59 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,712 | 0 | 06:34:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 627 | 0 | 06:34:08 |
| Anthropic announces its own chip before 2028? | $100 | 2,927 | 0 | 06:34:56 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,145 | 0 | 06:35:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,817 | 0 | 06:34:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,722 | 28 | 06:35:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
