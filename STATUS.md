# Recorder status

Shift `20270101T0722-53106309445`, updated 2027-01-01 10:53:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 29,635 events, 3,832 book snapshots, 44 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,775 | 0 | 10:53:09 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,897 | 2 | 10:53:33 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,284 | 0 | 10:53:32 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 731 | 0 | 10:53:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,574 | 0 | 10:53:22 |
| Anthropic announces its own chip before 2028? | $100 | 9,403 | 4 | 10:53:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,629 | 17 | 10:53:28 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,271 | 17 | 10:53:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,071 | 4 | 10:53:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
