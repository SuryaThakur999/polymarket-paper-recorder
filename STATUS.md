# Recorder status

Shift `20261217T1945-50141794402`, updated 2026-12-17 23:31:13 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,731 events, 4,116 book snapshots, 34 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,903 | 0 | 23:31:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,596 | 0 | 23:31:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,598 | 0 | 23:31:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,119 | 18 | 23:30:51 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,953 | 0 | 23:30:34 |
| Anthropic announces its own chip before 2028? | $100 | 2,636 | 0 | 23:31:08 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,147 | 0 | 23:31:10 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 9,933 | 0 | 23:31:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,847 | 16 | 23:31:09 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
