# Recorder status

Shift `20261210T0418-48470941865`, updated 2026-12-10 05:33:41 UTC. Paper only, public data, no keys, no orders.

This shift so far: 6,822 events, 1,374 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 287 | 0 | 05:33:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 118 | 1 | 05:32:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 460 | 2 | 05:33:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,762 | 4 | 05:32:44 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,771 | 0 | 05:33:34 |
| Anthropic announces its own chip before 2028? | $100 | 1,115 | 0 | 05:32:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 598 | 0 | 05:33:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 46 | 0 | 05:30:12 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 665 | 0 | 05:33:12 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
