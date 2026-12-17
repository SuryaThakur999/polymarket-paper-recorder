# Recorder status

Shift `20261217T1945-50141794402`, updated 2026-12-17 23:46:15 UTC. Paper only, public data, no keys, no orders.

This shift so far: 45,258 events, 4,422 book snapshots, 34 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,194 | 0 | 23:45:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,787 | 0 | 23:45:54 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,640 | 0 | 23:46:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,220 | 18 | 23:45:54 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,062 | 0 | 23:46:10 |
| Anthropic announces its own chip before 2028? | $100 | 2,855 | 0 | 23:45:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,322 | 0 | 23:46:08 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 10,128 | 0 | 23:46:06 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,050 | 16 | 23:45:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
