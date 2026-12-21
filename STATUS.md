# Recorder status

Shift `20261221T0454-50731252972`, updated 2026-12-21 10:39:38 UTC. Paper only, public data, no keys, no orders.

This shift so far: 100,000 events, 6,302 book snapshots, 71 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 17,604 | 2 | 10:39:27 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 22,045 | 0 | 10:39:33 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,750 | 0 | 10:39:31 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,615 | 0 | 10:39:30 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,110 | 0 | 10:39:17 |
| Anthropic announces its own chip before 2028? | $100 | 7,255 | 67 | 10:37:59 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 20,064 | 0 | 10:39:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,509 | 0 | 10:39:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,048 | 2 | 10:39:17 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
