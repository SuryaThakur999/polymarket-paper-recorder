# Recorder status

Shift `20270102T0333-53242665837`, updated 2027-01-02 07:35:19 UTC. Paper only, public data, no keys, no orders.

This shift so far: 25,795 events, 4,336 book snapshots, 47 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 862 | 0 | 07:32:03 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 761 | 0 | 07:34:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,875 | 0 | 07:35:18 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,865 | 0 | 07:35:17 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 886 | 0 | 07:35:18 |
| Anthropic announces its own chip before 2028? | $100 | 3,956 | 0 | 07:35:12 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,584 | 19 | 07:35:19 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,553 | 0 | 07:35:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,454 | 28 | 07:35:16 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
