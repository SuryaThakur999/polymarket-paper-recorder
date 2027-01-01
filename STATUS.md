# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 04:26:33 UTC. Paper only, public data, no keys, no orders.

This shift so far: 37,044 events, 3,242 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,560 | 0 | 04:25:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,669 | 0 | 04:24:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,750 | 2 | 04:26:31 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,162 | 0 | 04:26:27 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,392 | 0 | 04:16:16 |
| Anthropic announces its own chip before 2028? | $100 | 7,502 | 0 | 04:25:54 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,071 | 0 | 04:26:23 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 824 | 0 | 04:24:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,114 | 3 | 04:26:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
