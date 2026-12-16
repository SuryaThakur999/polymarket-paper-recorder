# Recorder status

Shift `20261216T0045-49686400153`, updated 2026-12-16 06:31:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 57,020 events, 6,284 book snapshots, 119 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 12,541 | 26 | 06:30:44 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,693 | 0 | 06:30:02 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,212 | 0 | 06:30:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,437 | 4 | 06:30:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,367 | 4 | 06:30:47 |
| Anthropic announces its own chip before 2028? | $100 | 4,591 | 8 | 06:30:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,193 | 77 | 06:30:49 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,198 | 0 | 06:30:49 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,788 | 0 | 06:30:43 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
