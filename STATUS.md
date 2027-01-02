# Recorder status

Shift `20270102T0333-53242665837`, updated 2027-01-02 04:49:48 UTC. Paper only, public data, no keys, no orders.

This shift so far: 7,448 events, 1,384 book snapshots, 26 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 271 | 0 | 04:47:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 130 | 0 | 04:49:04 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 530 | 0 | 04:49:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 838 | 0 | 04:49:46 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 294 | 0 | 04:49:31 |
| Anthropic announces its own chip before 2028? | $100 | 1,226 | 0 | 04:49:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,438 | 0 | 04:49:13 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 617 | 0 | 04:49:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,104 | 26 | 04:49:47 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
