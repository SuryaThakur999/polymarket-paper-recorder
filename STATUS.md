# Recorder status

Shift `20261217T1945-50141794402`, updated 2026-12-18 01:30:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 63,553 events, 6,280 book snapshots, 43 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,920 | 0 | 01:30:13 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,808 | 0 | 01:30:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,862 | 0 | 01:30:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,336 | 27 | 01:30:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,921 | 0 | 01:29:44 |
| Anthropic announces its own chip before 2028? | $100 | 4,146 | 0 | 01:30:33 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,140 | 0 | 01:30:08 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 15,407 | 0 | 01:30:32 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,013 | 16 | 01:30:16 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
