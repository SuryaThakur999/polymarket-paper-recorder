# Recorder status

Shift `20261209T0205-48210101490`, updated 2026-12-09 07:50:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,229 events, 6,210 book snapshots, 37 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,598 | 2 | 07:49:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,080 | 0 | 07:49:58 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,145 | 2 | 07:49:45 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,875 | 8 | 07:50:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 11,793 | 0 | 07:49:52 |
| Anthropic announces its own chip before 2028? | $100 | 4,188 | 2 | 07:50:05 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,029 | 16 | 07:50:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,429 | 7 | 07:49:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,092 | 0 | 07:49:43 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
