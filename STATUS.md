# Recorder status

Shift `20261209T0205-48210101490`, updated 2026-12-09 06:50:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,278 events, 5,142 book snapshots, 30 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,240 | 2 | 06:50:37 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 844 | 0 | 06:50:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,808 | 0 | 06:50:36 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,074 | 3 | 06:50:45 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 9,314 | 0 | 06:50:40 |
| Anthropic announces its own chip before 2028? | $100 | 3,365 | 2 | 06:50:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,585 | 16 | 06:50:40 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,930 | 7 | 06:50:19 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,118 | 0 | 06:50:09 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
