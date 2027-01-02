# Recorder status

Shift `20270102T0333-53242660483`, updated 2027-01-02 06:19:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 16,713 events, 2,988 book snapshots, 28 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 559 | 0 | 06:17:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 355 | 0 | 06:16:11 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,275 | 0 | 06:18:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,682 | 0 | 06:19:48 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 591 | 0 | 06:19:16 |
| Anthropic announces its own chip before 2028? | $100 | 2,672 | 0 | 06:19:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,467 | 0 | 06:19:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,599 | 0 | 06:19:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,513 | 28 | 06:19:54 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
