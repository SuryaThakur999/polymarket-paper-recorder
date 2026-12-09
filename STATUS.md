# Recorder status

Shift `20261209T0205-48210101490`, updated 2026-12-09 02:50:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 4,422 events, 834 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 232 | 0 | 02:49:33 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 130 | 0 | 02:48:49 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 223 | 0 | 02:50:02 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 14 | 2 | 02:40:16 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,052 | 0 | 02:49:54 |
| Anthropic announces its own chip before 2028? | $100 | 710 | 2 | 02:49:57 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 570 | 0 | 02:49:51 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,384 | 3 | 02:50:03 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 107 | 0 | 02:49:20 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
