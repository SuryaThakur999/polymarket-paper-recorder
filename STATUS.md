# Recorder status

Shift `20261215T1420-49561559937`, updated 2026-12-15 18:21:47 UTC. Paper only, public data, no keys, no orders.

This shift so far: 31,788 events, 4,384 book snapshots, 48 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,806 | 0 | 18:21:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,331 | 0 | 18:21:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,943 | 0 | 18:21:29 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 820 | 0 | 18:21:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,912 | 0 | 18:21:38 |
| Anthropic announces its own chip before 2028? | $100 | 3,691 | 2 | 18:21:44 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,837 | 32 | 18:20:55 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,207 | 0 | 18:21:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,241 | 14 | 18:21:37 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
