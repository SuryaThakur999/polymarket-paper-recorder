# Recorder status

Shift `20261227T1659-52141427216`, updated 2026-12-27 20:00:42 UTC. Paper only, public data, no keys, no orders.

This shift so far: 49,063 events, 3,314 book snapshots, 163 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,093 | 0 | 20:00:19 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 698 | 0 | 20:00:26 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,771 | 0 | 20:00:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,069 | 1 | 20:00:34 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,691 | 0 | 20:00:38 |
| Anthropic announces its own chip before 2028? | $100 | 10,201 | 162 | 20:00:41 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,040 | 0 | 20:00:41 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,072 | 0 | 20:00:39 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,428 | 0 | 20:00:32 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
