# Recorder status

Shift `20261217T0125-49950456804`, updated 2026-12-17 06:26:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 52,720 events, 5,434 book snapshots, 60 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,194 | 0 | 06:26:34 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,496 | 0 | 06:26:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,728 | 15 | 06:26:15 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,703 | 0 | 06:26:05 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,338 | 0 | 06:26:41 |
| Anthropic announces its own chip before 2028? | $100 | 4,850 | 0 | 06:26:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,789 | 43 | 06:26:44 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,391 | 0 | 06:26:16 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,231 | 2 | 06:26:39 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
