# Recorder status

Shift `20261214T1729-49348386925`, updated 2026-12-14 20:30:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 18,198 events, 3,262 book snapshots, 28 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,247 | 0 | 20:30:27 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 733 | 2 | 20:30:34 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,057 | 0 | 20:29:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 715 | 0 | 20:29:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,251 | 0 | 20:30:32 |
| Anthropic announces its own chip before 2028? | $100 | 2,224 | 0 | 20:30:28 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,096 | 24 | 20:30:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,652 | 2 | 20:30:09 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,223 | 0 | 20:30:27 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
