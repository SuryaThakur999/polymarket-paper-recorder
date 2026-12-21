# Recorder status

Shift `20261221T0454-50731252972`, updated 2026-12-21 09:25:23 UTC. Paper only, public data, no keys, no orders.

This shift so far: 82,835 events, 4,970 book snapshots, 71 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 14,574 | 2 | 09:25:23 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 18,991 | 0 | 09:25:15 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,188 | 0 | 09:24:53 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,800 | 0 | 09:24:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,559 | 0 | 09:25:21 |
| Anthropic announces its own chip before 2028? | $100 | 6,336 | 67 | 09:24:29 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 16,744 | 0 | 09:25:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,845 | 0 | 09:25:20 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,798 | 2 | 09:25:07 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
