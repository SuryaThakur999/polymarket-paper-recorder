# Recorder status

Shift `20261211T1401-48797857916`, updated 2026-12-11 18:32:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 31,900 events, 4,892 book snapshots, 32 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,955 | 0 | 18:31:57 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,164 | 0 | 18:32:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,103 | 6 | 18:32:02 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,667 | 0 | 18:31:42 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,912 | 0 | 18:32:00 |
| Anthropic announces its own chip before 2028? | $100 | 3,813 | 0 | 18:32:08 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,116 | 6 | 18:31:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,426 | 2 | 18:30:08 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,744 | 18 | 18:31:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
