# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 02:26:15 UTC. Paper only, public data, no keys, no orders.

This shift so far: 11,994 events, 1,098 book snapshots, 3 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,387 | 0 | 02:26:11 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 699 | 0 | 02:26:12 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,425 | 0 | 02:26:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 715 | 0 | 02:26:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 547 | 0 | 02:26:07 |
| Anthropic announces its own chip before 2028? | $100 | 3,436 | 0 | 02:26:14 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,457 | 0 | 02:26:11 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 373 | 0 | 02:26:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 955 | 3 | 02:25:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
