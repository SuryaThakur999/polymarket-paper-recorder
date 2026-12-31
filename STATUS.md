# Recorder status

Shift `20261230T2125-52843134715`, updated 2026-12-31 02:12:50 UTC. Paper only, public data, no keys, no orders.

This shift so far: 47,573 events, 5,174 book snapshots, 34 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,410 | 2 | 02:12:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 703 | 5 | 02:11:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,066 | 2 | 02:12:48 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,315 | 0 | 02:11:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,984 | 0 | 02:12:27 |
| Anthropic announces its own chip before 2028? | $100 | 18,549 | 2 | 02:12:50 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,644 | 0 | 02:12:22 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,500 | 0 | 02:12:46 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,402 | 23 | 02:12:48 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
