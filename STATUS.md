# Recorder status

Shift `20261211T1401-48797857916`, updated 2026-12-11 18:47:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 33,183 events, 5,162 book snapshots, 32 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,020 | 0 | 18:46:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,206 | 0 | 18:46:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,233 | 6 | 18:46:48 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,038 | 0 | 18:47:03 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,101 | 0 | 18:47:11 |
| Anthropic announces its own chip before 2028? | $100 | 3,968 | 0 | 18:46:54 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,183 | 6 | 18:46:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,625 | 2 | 18:46:39 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,809 | 18 | 18:46:59 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
