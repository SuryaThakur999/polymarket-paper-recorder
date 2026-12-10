# Recorder status

Shift `20261210T0418-48470941865`, updated 2026-12-10 06:33:49 UTC. Paper only, public data, no keys, no orders.

This shift so far: 12,541 events, 2,444 book snapshots, 15 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 676 | 0 | 06:33:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 209 | 1 | 06:33:48 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,094 | 2 | 06:33:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,997 | 10 | 06:33:48 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,170 | 0 | 06:33:45 |
| Anthropic announces its own chip before 2028? | $100 | 1,973 | 0 | 06:33:25 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 994 | 0 | 06:32:55 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 131 | 0 | 06:24:29 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,297 | 2 | 06:33:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
