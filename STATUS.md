# Recorder status

Shift `20261211T0317-48704584278`, updated 2026-12-11 07:32:46 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,113 events, 4,698 book snapshots, 19 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,618 | 1 | 07:27:59 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,123 | 0 | 07:32:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,356 | 0 | 07:31:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,423 | 3 | 07:30:10 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,850 | 0 | 07:32:20 |
| Anthropic announces its own chip before 2028? | $100 | 7,364 | 0 | 07:32:15 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,263 | 0 | 07:32:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,569 | 15 | 07:32:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,547 | 0 | 07:32:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
