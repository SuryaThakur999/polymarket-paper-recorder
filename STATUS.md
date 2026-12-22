# Recorder status

Shift `20261222T1229-51057542164`, updated 2026-12-22 14:30:08 UTC. Paper only, public data, no keys, no orders.

This shift so far: 45,064 events, 2,230 book snapshots, 39 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,822 | 0 | 14:30:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 8,437 | 0 | 14:29:50 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,706 | 0 | 14:30:02 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,436 | 32 | 14:30:05 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,493 | 0 | 14:30:07 |
| Anthropic announces its own chip before 2028? | $100 | 5,914 | 2 | 14:29:41 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,723 | 0 | 14:29:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,703 | 0 | 14:29:23 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,830 | 5 | 14:30:04 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
