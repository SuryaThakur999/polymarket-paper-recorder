# Recorder status

Shift `20261212T2000-49019509669`, updated 2026-12-12 23:30:56 UTC. Paper only, public data, no keys, no orders.

This shift so far: 53,712 events, 3,830 book snapshots, 50 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,049 | 0 | 23:30:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,963 | 0 | 23:29:19 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,907 | 0 | 23:30:44 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,290 | 0 | 23:27:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,621 | 0 | 23:30:53 |
| Anthropic announces its own chip before 2028? | $100 | 5,119 | 0 | 23:30:18 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,241 | 16 | 23:30:55 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,723 | 2 | 23:30:57 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,800 | 32 | 23:30:41 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
