# Recorder status

Shift `20261215T1420-49561559937`, updated 2026-12-15 19:37:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 43,663 events, 5,716 book snapshots, 48 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 10,426 | 0 | 19:36:56 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,729 | 0 | 19:37:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,464 | 0 | 19:37:05 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,340 | 0 | 19:37:00 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,467 | 0 | 19:36:21 |
| Anthropic announces its own chip before 2028? | $100 | 4,450 | 2 | 19:37:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,506 | 32 | 19:37:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,248 | 0 | 19:36:44 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,035 | 14 | 19:37:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
