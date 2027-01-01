# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-01 22:44:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 9,964 events, 1,100 book snapshots, 3 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 778 | 0 | 22:43:58 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,911 | 0 | 22:42:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 526 | 0 | 22:44:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 193 | 0 | 22:43:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 688 | 0 | 22:43:55 |
| Anthropic announces its own chip before 2028? | $100 | 1,669 | 0 | 22:44:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,416 | 0 | 22:44:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 653 | 0 | 22:43:48 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,130 | 3 | 22:44:10 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
