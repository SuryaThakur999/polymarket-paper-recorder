# Recorder status

Shift `20261210T0418-48470941865`, updated 2026-12-10 05:03:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 4,337 events, 834 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 107 | 0 | 05:03:12 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 68 | 1 | 05:02:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 203 | 2 | 05:03:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,394 | 3 | 05:03:33 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,055 | 0 | 05:03:29 |
| Anthropic announces its own chip before 2028? | $100 | 710 | 0 | 05:03:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 391 | 0 | 05:03:35 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6 | 0 | 04:38:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 403 | 0 | 05:03:36 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
