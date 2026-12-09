# Recorder status

Shift `20261209T0205-48210101490`, updated 2026-12-09 07:35:52 UTC. Paper only, public data, no keys, no orders.

This shift so far: 38,993 events, 5,958 book snapshots, 37 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,499 | 2 | 07:35:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,011 | 0 | 07:35:45 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,068 | 2 | 07:35:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,078 | 8 | 07:35:42 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 11,432 | 0 | 07:35:52 |
| Anthropic announces its own chip before 2028? | $100 | 3,871 | 2 | 07:34:28 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,002 | 16 | 07:35:11 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,266 | 7 | 07:35:35 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,766 | 0 | 07:35:41 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
