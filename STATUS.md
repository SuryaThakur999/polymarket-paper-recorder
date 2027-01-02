# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-02 03:29:08 UTC. Paper only, public data, no keys, no orders.

This shift so far: 59,949 events, 6,222 book snapshots, 84 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,898 | 0 | 03:24:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,261 | 0 | 03:27:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,819 | 2 | 03:28:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,821 | 0 | 03:28:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,383 | 0 | 03:26:08 |
| Anthropic announces its own chip before 2028? | $100 | 10,466 | 0 | 03:29:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,509 | 49 | 03:28:48 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,779 | 0 | 03:28:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 13,013 | 33 | 03:29:03 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
