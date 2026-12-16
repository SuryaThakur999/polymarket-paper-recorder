# Recorder status

Shift `20261216T0045-49686391000`, updated 2026-12-16 06:01:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 50,478 events, 5,760 book snapshots, 115 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,541 | 24 | 06:01:35 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,180 | 0 | 06:01:34 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,542 | 0 | 06:01:26 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,823 | 2 | 06:01:34 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,444 | 4 | 06:00:44 |
| Anthropic announces its own chip before 2028? | $100 | 4,153 | 8 | 06:01:26 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,921 | 77 | 06:01:24 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,253 | 0 | 06:00:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,621 | 0 | 06:01:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
