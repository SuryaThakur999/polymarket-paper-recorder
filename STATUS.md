# Recorder status

Shift `20261222T1229-51057532491`, updated 2026-12-22 16:00:28 UTC. Paper only, public data, no keys, no orders.

This shift so far: 69,937 events, 3,870 book snapshots, 41 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,172 | 0 | 16:00:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 11,772 | 0 | 16:00:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,309 | 0 | 16:00:24 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,115 | 32 | 15:59:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,297 | 0 | 16:00:20 |
| Anthropic announces its own chip before 2028? | $100 | 9,303 | 2 | 16:00:19 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,627 | 0 | 16:00:28 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,500 | 0 | 16:00:24 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,842 | 7 | 16:00:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
