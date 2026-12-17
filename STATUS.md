# Recorder status

Shift `20261217T1945-50141794402`, updated 2026-12-17 22:31:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 32,060 events, 3,000 book snapshots, 34 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,873 | 0 | 22:30:59 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,773 | 0 | 22:30:57 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,326 | 0 | 22:30:53 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,592 | 18 | 22:30:51 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,208 | 0 | 22:30:29 |
| Anthropic announces its own chip before 2028? | $100 | 1,885 | 0 | 22:30:48 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,918 | 0 | 22:31:03 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,391 | 0 | 22:30:28 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,095 | 16 | 22:30:54 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
