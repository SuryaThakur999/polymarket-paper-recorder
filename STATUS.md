# Recorder status

Shift `20270102T0333-53242660483`, updated 2027-01-02 04:34:40 UTC. Paper only, public data, no keys, no orders.

This shift so far: 6,061 events, 1,112 book snapshots, 24 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 264 | 0 | 04:34:11 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 87 | 0 | 04:34:39 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 428 | 0 | 04:34:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 606 | 0 | 04:34:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 228 | 0 | 04:34:32 |
| Anthropic announces its own chip before 2028? | $100 | 1,020 | 0 | 04:34:25 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,286 | 0 | 04:34:27 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 443 | 0 | 04:34:36 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,699 | 24 | 04:34:10 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
